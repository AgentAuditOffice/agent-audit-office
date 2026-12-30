# Summary

Generated: 2026-12-29T13:56:33 UTC  
Observation runs: 21 (2026-12-23T0807 – 2026-12-29T2007 JST)  
Reference time: 2026-12-29 12:00:00 UTC (the 90-day payment window ends here)  
Registered agents on Base: 1,243,772

## Grades

| Grade | Agents |
|---|---:|
| A | 14 |
| B | 34 |
| C | 3,200 |
| Not rated (observed) | 7,502 |
| Not rated (no endpoint, not observed) | 1,233,022 |

Only agents graded A are listed individually ([ratings_A.csv](ratings_A.csv)).

Self-Audit: 0 Self-Audits were sold in this report's window (2026-12-22 12:00 UTC to 2026-12-29 12:00 UTC), totalling 0 USDC; 0 were refunded. Free owner status checks answered while Report #6 was the latest report: 0.

Shared funders (from this report, methodology section 4). Payers of the same agent that were funded directly by one wallet now count as one payer, in addition to the linked-payer rule. A wallet that sent at least 0.10 USDC in a single transfer to more than 20 distinct addresses, or made more than 5,000 such transfers, does not link payers, so exchanges and other services that pay many people do not merge their users. In this report the rule merged 16 payers of 6 receiving wallets beyond the linked-payer rule (20 payers of 7 receiving wallets under both rules). Without it, 1 more agent would have been Grade A; it is not named, because only Grade A agents are named. All 14 agents that were Grade A in Report #6 remain Grade A. The rules were published on 2026-12-20, before this report's data was final, and apply to every agent as written. This rule follows suggestions by it44 (agentcontrolmap).

Shared funders just past the fan-out limit (methodology section 4). The table of that name lists every Grade A agent with two counts: wallets that funded two or more of its counted payers but did not link them only because they had paid 21 to 100 distinct addresses, and the counted payers those wallets funded. Agents with none show 0 and 0. 8 of this report's 14 Grade A agents have a non-zero line. Only counts are published; no wallet is named, and the counts do not imply wrongdoing by any wallet, payer or agent.

Correction (2026-12-30): 7 of the 14 Grade A agents, not 8, have a non-zero line. The table itself was correct.

Endpoints probed from a registry snapshot (methodology section 7.4). In this report's window 63 of 63 snapshots were fetched fresh from the registry and 0 used the fallback. Report #7 has 21 observation points on each chain.

Payment figures. Report #6 and this report both read x402 payments on-chain, so their payment tables can be compared with each other. They cannot be compared with Reports #1 to #5, which used the x402 subgraph.

Data note: the Base and Ethereum agent subgraphs reported indexing errors during this report's fetch. Checks against contract state (Base at 2026-12-29 12:32 UTC, Ethereum at 2026-12-29 13:49 UTC) found no agent missing from this report's data, and no missing feedback in samples of 186 Base agents and 178 Ethereum agents. The newest Ethereum feedback record is from 2026-12-20 21:38 UTC.

Next report: Report #8 (reference time 2027-01-05 12:00 UTC) uses the rules of this report with no changes. Its schedule was published in methodology section 13 before its observation window opened.

## Ethereum and BNB Chain

From this report, ERC-8004 agents on Ethereum and BNB Chain are rated with the same rules as Base (methodology, section 7). Only Grade A agents are named individually, so these chains appear as counts only.

### Ethereum (chainId 1)

Observation runs: 21 (2026-12-23T0809 – 2026-12-29T2009 JST), observation points: 21  
Registered agents on Ethereum: 65,966

| Grade | Agents |
|---|---:|
| A | not available |
| B | 19 |
| C | 1,017 |
| Not rated (observed) | 505 |
| Not rated (no endpoint, not observed) | 64,425 |

Grade A is not available on this chain (no verified x402 payment data).

### BNB Chain (chainId 56)

Observation runs: 21 (2026-12-23T0810 – 2026-12-29T2009 JST), observation points: 21  
Registered agents on BNB Chain: 426,187

| Grade | Agents |
|---|---:|
| A | not available |
| B | 13 |
| C | 1,281 |
| Not rated (observed) | 664 |
| Not rated (no endpoint, not observed) | 424,229 |

Grade A is not available on this chain (no verified x402 payment data).

## Liveness (latest run)

Run: 2026-12-29T2007 JST

| | Alive | Judged | Rate |
|---|---:|---:|---:|
| Endpoints | 3,978 | 13,961 | 28.5% |
| Agents | 3,259 | 10,136 | 32.2% |
| MCP | 485 | 4,201 | 11.5% |
| A2A | 634 | 2,286 | 27.7% |
| WEB | 2,791 | 7,298 | 38.2% |
| OASF | 68 | 176 | 38.6% |

## Observation record

Every full observation run (v3 criteria) of Base in this report's observation period. Runs are scheduled three times a day (08:07 / 14:07 / 20:07 JST) and started by a Cloudflare Workers Cron. Rates are over judged endpoints.

| # | Start (JST) | Observation point | Alive endpoints | Rate | Alive agents | Used for these grades |
|---:|---|:---:|---:|---:|---:|:---:|
| 1 | 2026-12-23 08:07 | 1 | 3,976 | 28.5% | 3,256 | ✓ |
| 2 | 2026-12-23 14:07 | 2 | 3,979 | 28.5% | 3,259 | ✓ |
| 3 | 2026-12-23 20:07 | 3 | 3,978 | 28.5% | 3,257 | ✓ |
| 4 | 2026-12-24 08:07 | 4 | 3,972 | 28.5% | 3,253 | ✓ |
| 5 | 2026-12-24 14:07 | 5 | 3,978 | 28.5% | 3,258 | ✓ |
| 6 | 2026-12-24 20:07 | 6 | 3,976 | 28.5% | 3,257 | ✓ |
| 7 | 2026-12-25 08:07 | 7 | 3,974 | 28.5% | 3,256 | ✓ |
| 8 | 2026-12-25 14:08 | 8 | 3,974 | 28.5% | 3,255 | ✓ |
| 9 | 2026-12-25 20:07 | 9 | 3,973 | 28.5% | 3,253 | ✓ |
| 10 | 2026-12-26 08:07 | 10 | 3,977 | 28.5% | 3,258 | ✓ |
| 11 | 2026-12-26 14:08 | 11 | 3,980 | 28.5% | 3,260 | ✓ |
| 12 | 2026-12-26 20:07 | 12 | 3,977 | 28.5% | 3,257 | ✓ |
| 13 | 2026-12-27 08:07 | 13 | 3,977 | 28.5% | 3,258 | ✓ |
| 14 | 2026-12-27 14:07 | 14 | 3,978 | 28.5% | 3,258 | ✓ |
| 15 | 2026-12-27 20:07 | 15 | 3,975 | 28.5% | 3,256 | ✓ |
| 16 | 2026-12-28 08:07 | 16 | 3,975 | 28.5% | 3,256 | ✓ |
| 17 | 2026-12-28 14:07 | 17 | 3,978 | 28.5% | 3,258 | ✓ |
| 18 | 2026-12-28 20:07 | 18 | 3,977 | 28.5% | 3,257 | ✓ |
| 19 | 2026-12-29 08:08 | 19 | 3,977 | 28.5% | 3,257 | ✓ |
| 20 | 2026-12-29 14:07 | 20 | 3,977 | 28.5% | 3,259 | ✓ |
| 21 | 2026-12-29 20:07 | 21 | 3,978 | 28.5% | 3,259 | ✓ |

Runs that started within 60 minutes of the previous run share one observation point. An agent counts as alive at a merged point only if it was alive in every run of that point.

## Feedback contamination

| Excluded as | Records | Share |
|---|---:|---:|
| Revoked feedback | 264 | 0.0% |
| Tags miner-vouch / botcoin | 390,882 | 56.9% |
| Senders with 10+ in one hour (388 senders) | 136,724 | 19.9% |
| Mutual rating (57,023 owner pairs) | 113,713 | 16.5% |
| Out-of-range values | 1,750 | 0.3% |
| Self-rating | 8 | 0.0% |
| Within clusters or networks (detected across Base, Ethereum and BNB Chain; 3 networks, 928 agents) | 2,235 | 0.3% |
| **Total excluded** | **645,576** | **93.9%** |
| Healthy feedback kept | 41,761 | 6.1% |

## Feedback scores by agent status

| Status | Agents | Rated agents | Feedback records | Scored | Mean score | Perfect-score rate |
|---|---:|---:|---:|---:|---:|---:|
| No endpoint | 1,233,022 | 160,853 | 650,451 | 258,645 | 83.8 | 59.2% |
| Live (stable: A, B, C) | 3,248 | 1,392 | 16,781 | 15,979 | 68.2 | 31.0% |
| Unstable or down | 7,502 | 2,428 | 20,105 | 20,081 | 69.6 | 8.2% |

Scores are on a 0–100 scale; a perfect score is 100. Records tagged miner-vouch or botcoin and values outside 0–100 are not scored. "Live" and "unstable or down" follow the stability rule in methodology.md; "no endpoint" agents were never observed.

## x402 payments (90 days to 2026-12-29 12:00:00 UTC)

| Item | Value |
|---|---:|
| Receiving wallets with x402 payments | 68 |
| Payments | 100,735 |
| Total amount (USDC) | 838.33 |
| Share paid by owners or other registered agents | 2.1% |
| Share received by the largest single wallet | 46.2% |

### Third-party payments before the reference time (2026-12-29 12:00:00 UTC)

| Window | Payments | Total (USDC) | Receiving wallets | Receiving agents | Payers |
|---|---:|---:|---:|---:|---:|
| 30 days | 32,040 | 231.69 | 31 | 21 | 131 |
| 90 days | 94,301 | 821.45 | 60 | 287 | 269 |

Third-party payments exclude payers that are the agent's owner, another wallet of the same owner, or any registered agent's wallet (see methodology.md). The table above this one counts all payments. Payments were fetched for the agentWallet of every observed agent, both the wallet in the candidate list and the agent's current wallet in the registry. From Report #6, payments are read on-chain: USDC transfers into those wallets for which the payer signed an EIP-3009 authorization, whichever facilitator submitted them (methodology.md section 4). Receiving agents are agents alive in the latest observation run whose agentWallet received a payment (several agents can share one wallet).

### Shared funders just past the fan-out limit (Grade A agents)

Wallets that funded two or more counted payers of the agent but did not link them only because they had sent at least 0.10 USDC in a single transfer to 21–100 distinct addresses, and the counted payers they funded (methodology.md section 4). Counts only; no wallet is named. They do not imply wrongdoing by any wallet, payer or agent.

| Agent | Wallets | Payers funded |
|---|---:|---:|
| AgentEinstein (8453:2060) | 0 | 0 |
| Moonbeam: text digest (sha256, keccak256) (8453:1170141) | 1 | 21 |
| APIbase (8453:399542) | 0 | 0 |
| Xona Agent (8453:17449) | 1 | 2 |
| ERC-8004 Trustless Agents Expert (8453:38718) | 0 | 0 |
| FrostyFi Gas Oracle (8453:54630) | 1 | 3 |
| Delx Agent (8453:14340) | 1 | 4 |
| EconDash (8453:47215) | 1 | 2 |
| memoryapi.org (8453:53923) | 3 | 6 |
| Captain Dackie (8453:1380) | 1 | 2 |
| Convrgent — KYH + BLAH + KYB (8453:27418) | 0 | 0 |
| BunnBase (8453:55673) | 0 | 0 |
| Velvet Unicorn (VU) (8453:38213) | 0 | 0 |
| WhiteMagic (8453:96639) | 0 | 0 |

See [methodology.md](https://github.com/AgentAuditOffice/agent-audit-office/blob/main/reports/2026-12-30-report-7/methodology.md) for definitions.
