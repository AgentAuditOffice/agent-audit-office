# Summary

Generated: 2026-12-15T12:57:12 UTC  
Observation runs: 21 (2026-12-09T0807 – 2026-12-15T2007 JST)  
Reference time: 2026-12-15 12:00:00 UTC (the 90-day payment window ends here)  
Registered agents on Base: 1,237,030

## Grades

| Grade | Agents |
|---|---:|
| A | 11 |
| B | 33 |
| C | 3,205 |
| Not rated (observed) | 7,502 |
| Not rated (no endpoint, not observed) | 1,226,279 |

Only agents graded A are listed individually ([ratings_A.csv](ratings_A.csv)).

Self-Audit: 1 Self-Audit was sold in this report's window (2026-12-08 12:00 UTC to 2026-12-15 12:00 UTC), totalling 1 USDC; 0 were refunded. Free owner status checks answered while Report #4 was the latest report: 0.

New Grade A rules (methodology section 4), published before this report's data was final: Grade A now also requires at least one counted third-party payment in the 30 days before the reference time, and payers of the same agent that are linked by funding count as one payer. Both rules follow reviews of Report #3 by it44 (agentcontrolmap): the 30-day rule from their finding that payments had stopped, and the linked-payer rule from their finding of payers linked by funding. In this report, 3 agents met every other Grade A condition but had no counted third-party payment in the last 30 days, and 1 agent fell below 3 distinct payers once linked payers were counted as one. These agents are graded by the B and C conditions. Reports #1 to #4 are not affected.

Payment data scope (fix). Reports #1 to #4 fetched x402 payments only for the agentWallets of agents alive in the last observation run, while the methodology applies the payment conditions to every stable agent. We re-checked those reports. Stable agents outside that scope: 1 in Report #1, 0 in Report #2, 5 in Report #3 and 47 in Report #4. The x402 subgraph has no payment to any of their wallets in the reports' payment windows, so no published grade changes. From this report, payments are fetched for the agentWallet of every observed agent, both the wallet in the candidate list and the agent's current wallet in the registry. Published reports are not changed.

Because wallets of agents that were down in the last run are now included, the payment tables in this report are larger than in earlier reports without any growth in payments. Like for like: on this report's data, the scope used in Reports #1 to #4 gives 1,764 payments in the 90-day window, against 6,822 in the table below (Report #4: 1,884). The 5,058 added payments all go to wallets of agents that are not rated.

Endpoints probed (fix from Report #6). Since the candidate lists were fixed (Base on 2026-11-16, Ethereum and BNB Chain on 2026-11-21), the probe used the endpoint URLs stored in those lists, not the endpoints in each agent's current registration as the methodology's data sources describe. Agents that changed an endpoint after that date were probed at the old URL. On 2026-12-11 this affected 6 observed agents on Base, 1 on Ethereum and 0 on BNB Chain. We re-checked Reports #3 and #4: no published grade would have differed. This report's observation window had already started, so it keeps the same method. From Report #6, each observation run probes the endpoints of a registry snapshot taken just before the run, and the snapshot's hash is recorded with the run. The set of observed agents stays fixed.

Data note: the Base and Ethereum agent subgraphs reported indexing errors during this report's fetch. Checks against contract state (Base at 2026-12-15 12:20 UTC, Ethereum at 2026-12-15 12:58 UTC) found no missing agents, and no missing feedback in samples of 186 agents on Base and 173 on Ethereum.

## Ethereum and BNB Chain

From this report, ERC-8004 agents on Ethereum and BNB Chain are rated with the same rules as Base (methodology, section 7). Only Grade A agents are named individually, so these chains appear as counts only.

### Ethereum (chainId 1)

Observation runs: 21 (2026-12-09T0809 – 2026-12-15T2009 JST), observation points: 21  
Registered agents on Ethereum: 56,977

| Grade | Agents |
|---|---:|
| A | not available |
| B | 19 |
| C | 1,021 |
| Not rated (observed) | 501 |
| Not rated (no endpoint, not observed) | 55,436 |

Grade A is not available on this chain (no verified x402 payment data).

### BNB Chain (chainId 56)

Observation runs: 21 (2026-12-09T0810 – 2026-12-15T2009 JST), observation points: 21  
Registered agents on BNB Chain: 425,072

| Grade | Agents |
|---|---:|
| A | not available |
| B | 13 |
| C | 1,295 |
| Not rated (observed) | 650 |
| Not rated (no endpoint, not observed) | 423,114 |

Grade A is not available on this chain (no verified x402 payment data).

## Liveness (latest run)

Run: 2026-12-15T2007 JST

| | Alive | Judged | Rate |
|---|---:|---:|---:|
| Endpoints | 3,978 | 13,957 | 28.5% |
| Agents | 3,263 | 10,137 | 32.2% |
| MCP | 482 | 4,199 | 11.5% |
| A2A | 635 | 2,285 | 27.8% |
| WEB | 2,793 | 7,297 | 38.3% |
| OASF | 68 | 176 | 38.6% |

## Observation record

Every full observation run (v3 criteria) of Base in this report's observation period. Runs are scheduled three times a day (08:07 / 14:07 / 20:07 JST) and started by a Cloudflare Workers Cron. Rates are over judged endpoints.

| # | Start (JST) | Observation point | Alive endpoints | Rate | Alive agents | Used for these grades |
|---:|---|:---:|---:|---:|---:|:---:|
| 1 | 2026-12-09 08:07 | 1 | 3,971 | 28.5% | 3,257 | ✓ |
| 2 | 2026-12-09 14:07 | 2 | 3,971 | 28.5% | 3,258 | ✓ |
| 3 | 2026-12-09 20:07 | 3 | 3,904 | 28.0% | 3,196 | ✓ |
| 4 | 2026-12-10 08:08 | 4 | 3,972 | 28.5% | 3,257 | ✓ |
| 5 | 2026-12-10 14:07 | 5 | 3,972 | 28.5% | 3,257 | ✓ |
| 6 | 2026-12-10 20:07 | 6 | 3,992 | 28.6% | 3,276 | ✓ |
| 7 | 2026-12-11 08:07 | 7 | 3,976 | 28.5% | 3,260 | ✓ |
| 8 | 2026-12-11 14:07 | 8 | 3,972 | 28.5% | 3,257 | ✓ |
| 9 | 2026-12-11 20:07 | 9 | 3,972 | 28.5% | 3,257 | ✓ |
| 10 | 2026-12-12 08:07 | 10 | 3,973 | 28.5% | 3,258 | ✓ |
| 11 | 2026-12-12 14:07 | 11 | 3,971 | 28.5% | 3,257 | ✓ |
| 12 | 2026-12-12 20:07 | 12 | 3,992 | 28.6% | 3,276 | ✓ |
| 13 | 2026-12-13 08:07 | 13 | 3,974 | 28.5% | 3,259 | ✓ |
| 14 | 2026-12-13 14:07 | 14 | 3,976 | 28.5% | 3,261 | ✓ |
| 15 | 2026-12-13 20:07 | 15 | 3,991 | 28.6% | 3,275 | ✓ |
| 16 | 2026-12-14 08:07 | 16 | 3,972 | 28.5% | 3,257 | ✓ |
| 17 | 2026-12-14 14:07 | 17 | 3,975 | 28.5% | 3,261 | ✓ |
| 18 | 2026-12-14 20:07 | 18 | 3,977 | 28.5% | 3,262 | ✓ |
| 19 | 2026-12-15 08:07 | 19 | 3,971 | 28.5% | 3,257 | ✓ |
| 20 | 2026-12-15 14:08 | 20 | 3,992 | 28.6% | 3,276 | ✓ |
| 21 | 2026-12-15 20:07 | 21 | 3,978 | 28.5% | 3,263 | ✓ |

Runs that started within 60 minutes of the previous run share one observation point. An agent counts as alive at a merged point only if it was alive in every run of that point.

## Feedback contamination

| Excluded as | Records | Share |
|---|---:|---:|
| Revoked feedback | 252 | 0.0% |
| Tags miner-vouch / botcoin | 390,882 | 56.9% |
| Senders with 10+ in one hour (385 senders) | 136,563 | 19.9% |
| Mutual rating (57,023 owner pairs) | 113,713 | 16.6% |
| Out-of-range values | 1,721 | 0.3% |
| Self-rating | 8 | 0.0% |
| Within clusters or networks (detected across Base, Ethereum and BNB Chain; 3 networks, 928 agents) | 2,235 | 0.3% |
| **Total excluded** | **645,374** | **93.9%** |
| Healthy feedback kept | 41,630 | 6.1% |

## Feedback scores by agent status

| Status | Agents | Rated agents | Feedback records | Scored | Mean score | Perfect-score rate |
|---|---:|---:|---:|---:|---:|---:|
| No endpoint | 1,226,279 | 160,760 | 650,120 | 258,343 | 83.8 | 59.2% |
| Live (stable: A, B, C) | 3,249 | 1,393 | 16,782 | 15,980 | 68.3 | 31.0% |
| Unstable or down | 7,502 | 2,427 | 20,102 | 20,078 | 69.6 | 8.2% |

Scores are on a 0–100 scale; a perfect score is 100. Records tagged miner-vouch or botcoin and values outside 0–100 are not scored. "Live" and "unstable or down" follow the stability rule in methodology.md; "no endpoint" agents were never observed.

## x402 payments (90 days to 2026-12-15 12:00:00 UTC)

| Item | Value |
|---|---:|
| Receiving wallets with x402 payments | 52 |
| Payments | 6,822 |
| Total amount (USDC) | 4,887.02 |
| Share paid by owners or other registered agents | 0.1% |
| Share received by the largest single wallet | 95.8% |

### Third-party payments before the reference time (2026-12-15 12:00:00 UTC)

| Window | Payments | Total (USDC) | Receiving wallets | Receiving agents | Payers |
|---|---:|---:|---:|---:|---:|
| 30 days | 1,535 | 71.46 | 30 | 24 | 53 |
| 90 days | 6,315 | 4,882.48 | 49 | 41 | 256 |

Third-party payments exclude payers that are the agent's owner, another wallet of the same owner, or any registered agent's wallet (see methodology.md). The table above this one counts all payments. Payments were fetched for the agentWallet of every observed agent, both the wallet in the candidate list and the agent's current wallet in the registry. Receiving agents are agents alive in the latest observation run whose agentWallet received a payment (several agents can share one wallet).

See [methodology.md](https://github.com/AgentAuditOffice/agent-audit-office/blob/main/reports/2026-12-16-report-5/methodology.md) for definitions.
