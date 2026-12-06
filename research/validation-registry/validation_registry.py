#!/usr/bin/env python3
"""Read every ERC-8004 validation request on Base from contract state, with only a public Base RPC URL.

For each request it records the validator and, at the block where the request was made, the requesting agent's
owner, agentWallet, token approval (getApproved) and operator approval (isApprovedForAll(owner, validator)).
Everything is read with eth_call at fixed blocks, so a run pinned to the same --block gives the same output.

Method (no event logs needed):
  1. Find the highest agentId at the pinned block (the IdentityRegistry has no totalSupply; bisect ownerOf).
  2. getAgentValidations(agentId) for every agentId 1..max, 500 per call through Multicall3 aggregate3.
  3. getValidationStatus(requestHash) for each request: validator, agentId, response, responseHash, tag, lastUpdate.
  4. The request block: bisect for the first block where getValidationStatus stops reverting (lastUpdate cannot be
     used: it is overwritten when the validator responds).
  5. At the request block: ownerOf, getAgentWallet, getApproved, isApprovedForAll(owner, validator).

usage:  python3 validation_registry.py [--rpc URL] [--block N] [--max-agent-id N] [--out validation_requests.csv]
needs:  pip install requests eth-abi pycryptodome
"""
from __future__ import annotations

import argparse
import csv
import sys
import time
from datetime import datetime, timezone

import requests
from Crypto.Hash import keccak
from eth_abi import decode, encode

IDENTITY = "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"    # ERC-8004 IdentityRegistry, Base mainnet
VALIDATION = "0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58"  # ERC-8004 ValidationRegistry, Base mainnet
MULTICALL3 = "0xcA11bde05977b3631167028862bE2a173976CA11"
DEPLOY_BLOCK = 41663785   # first Base block with code at the ValidationRegistry proxy
ZERO = "0x" + "0" * 40
FIELDS = ["request_hash", "agent_id", "validator", "request_block", "request_time_utc", "response", "response_hash",
          "tag", "last_update", "owner_at_request", "agent_wallet_at_request", "get_approved_at_request",
          "validator_is_approved_for_all_at_request"]


def sel(sig: str) -> bytes:
    h = keccak.new(digest_bits=256); h.update(sig.encode()); return h.digest()[:4]


class Rpc:
    def __init__(self, url: str, min_interval: float = 0.25) -> None:
        self.url, self.min_interval, self.last = url, min_interval, 0.0
        self.s = requests.Session()

    def call(self, method: str, params: list, retries: int = 8):
        for attempt in range(retries):
            time.sleep(max(0.0, self.last + self.min_interval - time.monotonic()))
            self.last = time.monotonic()
            try:
                r = self.s.post(self.url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=60)
                if r.status_code == 200:
                    d = r.json()
                    if "error" not in d:
                        return d["result"]
                    msg = str(d["error"])
                    if "rate" not in msg.lower() and "limit" not in msg.lower():
                        raise RevertError(msg)   # a revert is an answer, not a network problem
                else:
                    msg = f"HTTP {r.status_code}"
            except requests.RequestException as e:
                msg = type(e).__name__
            time.sleep(min(30, 2 ** attempt))
        raise RuntimeError(f"{method} failed after {retries} tries ({msg})")

    def eth_call(self, to: str, data: bytes, block: int) -> str:
        return self.call("eth_call", [{"to": to, "data": "0x" + data.hex()}, hex(block)])

    def timestamp(self, block: int) -> int:
        return int(self.call("eth_getBlockByNumber", [hex(block), False])["timestamp"], 16)


class RevertError(RuntimeError):
    pass


def owner_of(rpc: Rpc, agent: int, block: int) -> str | None:
    try:
        return "0x" + rpc.eth_call(IDENTITY, sel("ownerOf(uint256)") + encode(["uint256"], [agent]), block)[-40:].lower()
    except RevertError:
        return None


def max_agent_id(rpc: Rpc, block: int) -> int:
    hi = 1
    while owner_of(rpc, hi, block):          # grow until an ID does not exist yet
        hi *= 2
    lo = hi // 2                              # lo exists, hi does not
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if owner_of(rpc, mid, block):
            lo = mid
        else:
            hi = mid
    return lo


def scan(rpc: Rpc, max_id: int, block: int, batch: int = 500) -> dict[int, list[str]]:
    gav, agg = sel("getAgentValidations(uint256)"), sel("aggregate3((address,bool,bytes)[])")
    found: dict[int, list[str]] = {}
    for start in range(1, max_id + 1, batch):
        ids = list(range(start, min(start + batch, max_id + 1)))
        calls = [(VALIDATION, True, gav + encode(["uint256"], [a])) for a in ids]
        res = rpc.eth_call(MULTICALL3, agg + encode(["(address,bool,bytes)[]"], [calls]), block)
        (results,) = decode(["(bool,bytes)[]"], bytes.fromhex(res[2:]))
        for a, (ok, ret) in zip(ids, results):
            if not ok:   # never skip silently: a missed call could hide requests
                raise SystemExit(f"getAgentValidations({a}) failed at block {block}; re-run, or try another RPC")
            (hashes,) = decode(["bytes32[]"], ret)
            if hashes:
                found[a] = ["0x" + h.hex() for h in hashes]
        if (start // batch) % 200 == 0:
            print(f"  scanned {ids[-1]:,}/{max_id:,}, agents with requests so far: {len(found)}", flush=True)
    return found


def status(rpc: Rpc, h: str, block: int):
    try:
        r = rpc.eth_call(VALIDATION, sel("getValidationStatus(bytes32)") + bytes.fromhex(h[2:]), block)
    except RevertError:
        return None                           # the request does not exist yet at this block
    if r in ("0x", None):
        return None
    return decode(["address", "uint256", "uint8", "bytes32", "string", "uint256"], bytes.fromhex(r[2:]))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--rpc", default="https://mainnet.base.org", help="Base mainnet JSON-RPC URL (archive state needed)")
    ap.add_argument("--block", type=int, default=None, help="block to pin all reads to (default: latest, printed)")
    ap.add_argument("--max-agent-id", type=int, default=None, help="skip the search for the highest agentId")
    ap.add_argument("--out", default="validation_requests.csv")
    a = ap.parse_args()
    rpc = Rpc(a.rpc)
    pin = a.block if a.block is not None else int(rpc.call("eth_blockNumber", []), 16)
    max_id = a.max_agent_id or max_agent_id(rpc, pin)
    print(f"pinned block {pin} ({datetime.fromtimestamp(rpc.timestamp(pin), timezone.utc):%Y-%m-%d %H:%M} UTC), "
          f"agentIds 1..{max_id:,}", flush=True)
    found = scan(rpc, max_id, pin)

    rows = []
    for agent, hashes in sorted(found.items()):
        for h in hashes:
            st = status(rpc, h, pin)
            if st is None:
                continue
            validator, aid, resp, rhash, tag, last = st
            lo, hi = DEPLOY_BLOCK, pin                      # first block where the request exists
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if status(rpc, h, mid) is None:
                    lo = mid
                else:
                    hi = mid
            v = validator.lower()
            owner = owner_of(rpc, aid, hi) or ""
            wallet = "0x" + rpc.eth_call(IDENTITY, sel("getAgentWallet(uint256)") + encode(["uint256"], [aid]), hi)[-40:].lower()
            approved = "0x" + rpc.eth_call(IDENTITY, sel("getApproved(uint256)") + encode(["uint256"], [aid]), hi)[-40:].lower()
            operator = bool(decode(["bool"], bytes.fromhex(rpc.eth_call(
                IDENTITY, sel("isApprovedForAll(address,address)") + encode(["address", "address"], [owner or ZERO, v]), hi)[2:]))[0])
            rows.append({"request_hash": h, "agent_id": f"8453:{aid}", "validator": v, "request_block": hi,
                         "request_time_utc": datetime.fromtimestamp(rpc.timestamp(hi), timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                         "response": resp, "response_hash": "0x" + rhash.hex(), "tag": tag, "last_update": last,
                         "owner_at_request": owner, "agent_wallet_at_request": wallet,
                         "get_approved_at_request": approved, "validator_is_approved_for_all_at_request": operator})
    rows.sort(key=lambda r: (r["request_block"], r["request_hash"]))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    def is_(r, col):
        return r[col] not in ("", ZERO) and r["validator"] == r[col]
    print(f"\n{len(rows)} requests from {len({r['agent_id'] for r in rows})} agents -> {a.out}")
    print(f"  validator = owner at request:            {sum(is_(r, 'owner_at_request') for r in rows)}")
    print(f"  validator = agentWallet at request:      {sum(is_(r, 'agent_wallet_at_request') for r in rows)}")
    print(f"  validator = getApproved at request:      {sum(is_(r, 'get_approved_at_request') for r in rows)}")
    print(f"  validator approved for all at request:   {sum(r['validator_is_approved_for_all_at_request'] for r in rows)}")
    print(f"  none of these:                           {sum(not any(is_(r, c) for c in ('owner_at_request', 'agent_wallet_at_request', 'get_approved_at_request')) and not r['validator_is_approved_for_all_at_request'] for r in rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
