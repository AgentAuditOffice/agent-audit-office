# ERC-8004 Validation Registry on Base: reproducible request list

This script lists every validation request in the ERC-8004 ValidationRegistry on Base mainnet. For each request it also records the requesting agent's owner, agentWallet and approvals as they stood when the request was made. It needs only a public Base RPC URL: no API key, no subgraph and no event logs.

```bash
pip install requests eth-abi pycryptodome
```

```bash
python3 validation_registry.py --block 62118830 --out validation_requests.csv
```

With `--block`, every read is pinned to that block, so anyone gets the same output. Without it, the latest block is used and printed. The public endpoint (`https://mainnet.base.org`) serves the historical state the script needs. A full run makes about 2,500 batched calls plus a few hundred single calls, which takes roughly 15–30 minutes at the built-in pace of 4 calls per second. Use `--rpc` to point at another Base archive node.

## Contracts (Base mainnet, chainId 8453)

| Contract | Address |
|---|---|
| ValidationRegistry (UUPS proxy; `getVersion()` = 2.0.0) | `0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58` |
| IdentityRegistry | `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` |
| Multicall3 (used for batching) | `0xcA11bde05977b3631167028862bE2a173976CA11` |

The ValidationRegistry address is the mainnet `validationRegistry` in the ERC-8004 contracts repository ([scripts/addresses.ts](https://github.com/erc-8004/erc-8004-contracts/blob/main/scripts/addresses.ts)). On Base, `getIdentityRegistry()` returns the IdentityRegistry above.

## Events (for reference; the script does not read logs)

Both signatures appear in the deployed implementation's bytecode:

| Event | topic0 |
|---|---|
| `ValidationRequest(address,uint256,string,bytes32)` | `0x530436c3634a98e1e626b0898be2f1e9980cc1bd2a78c07a0aba52d0a48a5059` |
| `ValidationResponse(address,uint256,bytes32,uint8,string,bytes32,string)` | `0xafddf629e874ccc3963b6a888c477bd464a6c8525024fc88759ea3b2326349ae` |

The script reads contract state instead of logs, because public RPC endpoints often refuse or limit `eth_getLogs` over wide ranges. Every request is stored per agent, so a state read is complete.

## Block range

From block **41663785**, the first block with code at the ValidationRegistry proxy, up to the pinned block. AAO's count used block **62118830** (2026-11-25 13:42 UTC).

## Method

1. **Highest agentId** at the pinned block. The IdentityRegistry has no `totalSupply()`, so the script bisects `ownerOf`. You can skip this with `--max-agent-id`.
2. **Requests:** `getAgentValidations(agentId)` for every agentId from 1 to that maximum, 500 per call through Multicall3 `aggregate3`. The script stops if any call fails, so no request is skipped silently.
3. **Details:** `getValidationStatus(requestHash)` for each request.
4. **Request block:** the first block where `getValidationStatus` stops reverting, found by bisection. `lastUpdate` can't be used for this, because it is overwritten when the validator responds.
5. **At the request block**, from the IdentityRegistry: `ownerOf`, `getAgentWallet`, `getApproved` and `isApprovedForAll(owner, validator)`.

## Output columns (`validation_requests.csv`)

| Column | Meaning |
|---|---|
| `request_hash` | The request's ID in the ValidationRegistry |
| `agent_id` | The requesting agent, `8453:<agentId>` |
| `validator` | The validator address named in the request |
| `request_block`, `request_time_utc` | The block (and its time) where the request first exists |
| `response` | The validator's response, 0–100 (0 if none) |
| `response_hash`, `tag` | From the validator's response (zero or empty if none) |
| `last_update` | The registry's `lastUpdate` (changes when the validator responds) |
| `owner_at_request` | `ownerOf(agentId)` at the request block |
| `agent_wallet_at_request` | `getAgentWallet(agentId)` at the request block (zero address if not set) |
| `get_approved_at_request` | `getApproved(agentId)` at the request block (zero address if none) |
| `validator_is_approved_for_all_at_request` | `isApprovedForAll(owner, validator)` at the request block |

The script also prints totals: how many validators equal the owner, the agentWallet or the approved address, are approved operators, or none of these. It assigns no labels or scores to agents. The CSV holds on-chain facts only.

## Limitations

- **Base only.** Other chains have their own registry deployments.
- **Ownership only.** The comparisons cover the requesting agent's own addresses. A validator that is unrelated to the agent's owner and wallet can still be related to it in ways the chain doesn't show.
- **Range.** agentIds are scanned from 1 to the highest existing ID at the pinned block.

License: the script and this README are under CC BY 4.0, like the rest of this repository.
