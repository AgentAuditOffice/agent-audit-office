# Summary

Generated: 2026-12-22T18:33:24 UTC  
Observation runs: 20 (2026-12-16T1407 – 2026-12-22T2007 JST)  
Reference time: 2026-12-22 12:00:00 UTC (the 90-day payment window ends here)  
Registered agents on Base: 1,240,555

## Grades

| Grade | Agents |
|---|---:|
| A | 14 |
| B | 34 |
| C | 3,202 |
| Not rated (observed) | 7,500 |
| Not rated (no endpoint, not observed) | 1,229,805 |

Only agents graded A are listed individually ([ratings_A.csv](ratings_A.csv)).

Self-Audit: 0 Self-Audits were sold in this report's window (2026-12-15 12:00 UTC to 2026-12-22 12:00 UTC), totalling 0 USDC; 0 were refunded. Free owner status checks answered while Report #5 was the latest report: 0.

Missed observation run. The scheduled run at 2026-12-15 23:07 UTC did not complete because of a software error and recorded no results on any chain. It was not re-run, as the schedule fixes three runs a day. Report #6 therefore has 20 observation points on each chain instead of 21. The error was fixed before the next run; every other run in the window completed on all three chains.

Endpoints probed from a registry snapshot (from this report, methodology section 7.4). Each observation run now probes the endpoints in a snapshot of the registry taken just before the run, instead of the URLs stored in the candidate lists, and the SHA-256 of the snapshot is recorded with the run. In this report's window 60 of 60 snapshots were fetched fresh from the registry and 0 used the fallback. The candidate lists are unchanged from Report #5. One Base agent's current registry entry lists no endpoint, so it was not observed in this report; on Ethereum and BNB Chain the observed agents are the same as in Report #5.

x402 payments read on-chain (from this report, methodology sections 1, 4 and 5). Payments now come from Base itself: a USDC transfer into an observed agent's agentWallet counts when the payer signed an EIP-3009 authorization for it, whichever facilitator submitted it. Until Report #5 we used the x402 subgraph, which indexes only some facilitators. Every payment the subgraph lists for these wallets and this window was also found on-chain. Reports #1 to #5 are not affected.

Read the payment figures like for like. Reports #1 to #5 counted only the payments the x402 subgraph indexes, which covers some facilitators. From this report the tables include every qualifying payment on Base, so they are much larger than before. Most of the difference is coverage, not growth; the on-chain rule can also count gasless EIP-3009 transfers that are not x402 payments (methodology section 5). For the same wallets and the same 90 days, the subgraph lists 6,330 payments from 298 payers; the on-chain rule finds 96,312 payments from 559 payers. Payments are also concentrated: the receiving wallet with the most payments has 77.9% of all payments, and the top three have 95.7%. Payment totals in this report cannot be compared with totals in earlier reports. To compare with Report #5, use the subgraph figures above.

Grade A and the source change. Grade A can grow in this report for the same reason the payment tables grow. Reading payments on-chain finds third-party payers that the subgraph never listed, so some agents meet the payment condition only with those payers. That is a change in what we can observe, not evidence that more agents started being paid this week. The rules did not change: every agent is graded by the rules published for this report, and no agent was treated differently. Re-scoring Report #5's data with the on-chain source, no agent that was Grade A lost it. Three of this report's Grade A agents would not have met the payment condition under the subgraph source.

Data note: the Base and Ethereum agent subgraphs reported indexing errors during this report's fetch. Checks against contract state (Base at 2026-12-22 18:04 UTC, Ethereum at 2026-12-22 18:23 UTC) found no agent missing from this report's data, and no missing feedback in samples of 186 agents on each chain.

Next report: from Report #7, payers funded directly by the same wallet count as one payer (shared funders), and each Grade A agent's line shows how many shared funders sat just past the fan-out limit (counts only). The full definition was published in methodology section 4 on 2026-12-20, before Report #6's data was final and before Report #7's observation window opened. This rule follows suggestions by it44 (agentcontrolmap). Report #6 is not affected.

## Ethereum and BNB Chain

From this report, ERC-8004 agents on Ethereum and BNB Chain are rated with the same rules as Base (methodology, section 7). Only Grade A agents are named individually, so these chains appear as counts only.

### Ethereum (chainId 1)

Observation runs: 20 (2026-12-16T1410 – 2026-12-22T2009 JST), observation points: 20  
Registered agents on Ethereum: 58,226

| Grade | Agents |
|---|---:|
| A | not available |
| B | 19 |
| C | 1,017 |
| Not rated (observed) | 505 |
| Not rated (no endpoint, not observed) | 56,685 |

Grade A is not available on this chain (no verified x402 payment data).

### BNB Chain (chainId 56)

Observation runs: 20 (2026-12-16T1410 – 2026-12-22T2010 JST), observation points: 20  
Registered agents on BNB Chain: 425,516

| Grade | Agents |
|---|---:|
| A | not available |
| B | 13 |
| C | 1,291 |
| Not rated (observed) | 654 |
| Not rated (no endpoint, not observed) | 423,558 |

Grade A is not available on this chain (no verified x402 payment data).

## Liveness (latest run)

Run: 2026-12-22T2007 JST

| | Alive | Judged | Rate |
|---|---:|---:|---:|
| Endpoints | 3,981 | 13,961 | 28.5% |
| Agents | 3,259 | 10,136 | 32.2% |
| MCP | 485 | 4,201 | 11.5% |
| A2A | 637 | 2,286 | 27.9% |
| WEB | 2,791 | 7,298 | 38.2% |
| OASF | 68 | 176 | 38.6% |

## Observation record

Every full observation run (v3 criteria) of Base in this report's observation period. Runs are scheduled three times a day (08:07 / 14:07 / 20:07 JST) and started by a Cloudflare Workers Cron. Rates are over judged endpoints.

| # | Start (JST) | Observation point | Alive endpoints | Rate | Alive agents | Used for these grades |
|---:|---|:---:|---:|---:|---:|:---:|
| 1 | 2026-12-16 14:07 | 1 | 3,981 | 28.5% | 3,260 | ✓ |
| 2 | 2026-12-16 20:07 | 2 | 3,980 | 28.5% | 3,260 | ✓ |
| 3 | 2026-12-17 08:07 | 3 | 3,940 | 28.2% | 3,258 | ✓ |
| 4 | 2026-12-17 14:07 | 4 | 3,983 | 28.5% | 3,263 | ✓ |
| 5 | 2026-12-17 20:07 | 5 | 3,981 | 28.5% | 3,260 | ✓ |
| 6 | 2026-12-18 08:08 | 6 | 3,995 | 28.6% | 3,277 | ✓ |
| 7 | 2026-12-18 14:07 | 7 | 3,982 | 28.5% | 3,260 | ✓ |
| 8 | 2026-12-18 20:07 | 8 | 3,980 | 28.5% | 3,259 | ✓ |
| 9 | 2026-12-19 08:07 | 9 | 3,983 | 28.5% | 3,262 | ✓ |
| 10 | 2026-12-19 14:08 | 10 | 3,981 | 28.5% | 3,260 | ✓ |
| 11 | 2026-12-19 20:07 | 11 | 3,982 | 28.5% | 3,261 | ✓ |
| 12 | 2026-12-20 08:07 | 12 | 3,979 | 28.5% | 3,260 | ✓ |
| 13 | 2026-12-20 14:08 | 13 | 3,997 | 28.6% | 3,277 | ✓ |
| 14 | 2026-12-20 20:07 | 14 | 3,979 | 28.5% | 3,261 | ✓ |
| 15 | 2026-12-21 08:07 | 15 | 3,980 | 28.5% | 3,261 | ✓ |
| 16 | 2026-12-21 14:07 | 16 | 3,983 | 28.5% | 3,262 | ✓ |
| 17 | 2026-12-21 20:07 | 17 | 3,978 | 28.5% | 3,260 | ✓ |
| 18 | 2026-12-22 08:07 | 18 | 3,979 | 28.5% | 3,258 | ✓ |
| 19 | 2026-12-22 14:07 | 19 | 3,978 | 28.5% | 3,259 | ✓ |
| 20 | 2026-12-22 20:07 | 20 | 3,981 | 28.5% | 3,259 | ✓ |

Runs that started within 60 minutes of the previous run share one observation point. An agent counts as alive at a merged point only if it was alive in every run of that point.

## Feedback contamination

| Excluded as | Records | Share |
|---|---:|---:|
| Revoked feedback | 264 | 0.0% |
| Tags miner-vouch / botcoin | 390,882 | 56.9% |
| Senders with 10+ in one hour (385 senders) | 136,600 | 19.9% |
| Mutual rating (57,023 owner pairs) | 113,713 | 16.6% |
| Out-of-range values | 1,725 | 0.3% |
| Self-rating | 8 | 0.0% |
| Within clusters or networks (detected across Base, Ethereum and BNB Chain; 3 networks, 928 agents) | 2,235 | 0.3% |
| **Total excluded** | **645,427** | **93.9%** |
| Healthy feedback kept | 41,654 | 6.1% |

## Feedback scores by agent status

| Status | Agents | Rated agents | Feedback records | Scored | Mean score | Perfect-score rate |
|---|---:|---:|---:|---:|---:|---:|
| No endpoint | 1,229,805 | 160,783 | 650,196 | 258,415 | 83.8 | 59.2% |
| Live (stable: A, B, C) | 3,250 | 1,394 | 16,788 | 15,986 | 68.2 | 31.0% |
| Unstable or down | 7,500 | 2,426 | 20,097 | 20,073 | 69.6 | 8.2% |

Scores are on a 0–100 scale; a perfect score is 100. Records tagged miner-vouch or botcoin and values outside 0–100 are not scored. "Live" and "unstable or down" follow the stability rule in methodology.md; "no endpoint" agents were never observed.

## x402 payments (90 days to 2026-12-22 12:00:00 UTC)

| Item | Value |
|---|---:|
| Receiving wallets with x402 payments | 74 |
| Payments | 96,312 |
| Total amount (USDC) | 4,348.72 |
| Share paid by owners or other registered agents | 0.4% |
| Share received by the largest single wallet | 80.3% |

### Third-party payments before the reference time (2026-12-22 12:00:00 UTC)

| Window | Payments | Total (USDC) | Receiving wallets | Receiving agents | Payers |
|---|---:|---:|---:|---:|---:|
| 30 days | 28,885 | 231.69 | 30 | 20 | 116 |
| 90 days | 90,392 | 4,332.56 | 68 | 295 | 366 |

Third-party payments exclude payers that are the agent's owner, another wallet of the same owner, or any registered agent's wallet (see methodology.md). The table above this one counts all payments. Payments were fetched for the agentWallet of every observed agent, both the wallet in the candidate list and the agent's current wallet in the registry. From Report #6, payments are read on-chain: USDC transfers into those wallets for which the payer signed an EIP-3009 authorization, whichever facilitator submitted them (methodology.md section 4). Receiving agents are agents alive in the latest observation run whose agentWallet received a payment (several agents can share one wallet).

See [methodology.md](https://github.com/AgentAuditOffice/agent-audit-office/blob/main/reports/2026-12-23-report-6/methodology.md) for definitions.
