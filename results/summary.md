# Summary

Generated: 2026-12-08T12:33:32 UTC  
Observation runs: 21 (2026-12-02T0807 – 2026-12-08T2007 JST)  
Reference time: 2026-12-08 12:00:00 UTC (the 90-day payment window ends here)  
Registered agents on Base: 1,234,505

## Grades

| Grade | Agents |
|---|---:|
| A | 15 |
| B | 29 |
| C | 3,131 |
| Not rated (observed) | 7,576 |
| Not rated (no endpoint, not observed) | 1,223,754 |

Only agents graded A are listed individually ([ratings_A.csv](ratings_A.csv)).

Self-Audit: none were sold in this report's window.

An outside reviewer re-checked Report #3 against public USDC transfers and found that our Grade A rule does not require recent payments: an agent can keep a Grade A on third-party payments that stopped weeks before the reference time. We had listed this check as under consideration since Report #1. From Report #5, Grade A also requires at least one counted third-party payment in the 30 days before the reference time (methodology section 4). The rule was published before Report #5's data is final and is not applied to Report #4, so no Report #4 grade changes. The review also showed that our x402 data source does not index every facilitator, so payer counts can be lower than the true number (methodology section 5). The reviewer also found signs that some counted payers are linked or behave like automated test clients; we are evaluating rules for Report #5.

Data notes: BNB Chain feedback resumed on 2026-12-04, after none since 2026-11-20. This points to inactivity rather than a data gap, which closes the Report #3 data note. The Ethereum subgraph again reported indexing errors; a check against contract state found no missing agents or feedback.

## Ethereum and BNB Chain

From this report, ERC-8004 agents on Ethereum and BNB Chain are rated with the same rules as Base (methodology, section 7). Only Grade A agents are named individually, so these chains appear as counts only.

### Ethereum (chainId 1)

Observation runs: 21 (2026-12-02T0809 – 2026-12-08T2009 JST), observation points: 21  
Registered agents on Ethereum: 56,891

| Grade | Agents |
|---|---:|
| A | not available |
| B | 16 |
| C | 974 |
| Not rated (observed) | 551 |
| Not rated (no endpoint, not observed) | 55,350 |

Grade A is not available on this chain (no verified x402 payment data).

### BNB Chain (chainId 56)

Observation runs: 21 (2026-12-02T0809 – 2026-12-08T2009 JST), observation points: 21  
Registered agents on BNB Chain: 422,668

| Grade | Agents |
|---|---:|
| A | not available |
| B | 14 |
| C | 1,301 |
| Not rated (observed) | 643 |
| Not rated (no endpoint, not observed) | 420,710 |

Grade A is not available on this chain (no verified x402 payment data).

## Liveness (latest run)

Run: 2026-12-08T2007 JST

| | Alive | Judged | Rate |
|---|---:|---:|---:|
| Endpoints | 3,924 | 13,957 | 28.1% |
| Agents | 3,215 | 10,137 | 31.7% |
| MCP | 476 | 4,199 | 11.3% |
| A2A | 634 | 2,285 | 27.7% |
| WEB | 2,746 | 7,297 | 37.6% |
| OASF | 68 | 176 | 38.6% |

## Observation record

Every full observation run (v3 criteria) of Base in this report's observation period. Runs are scheduled three times a day (08:07 / 14:07 / 20:07 JST) and started by a Cloudflare Workers Cron. Rates are over judged endpoints.

| # | Start (JST) | Observation point | Alive endpoints | Rate | Alive agents | Used for these grades |
|---:|---|:---:|---:|---:|---:|:---:|
| 1 | 2026-12-02 08:07 | 1 | 3,900 | 27.9% | 3,186 | ✓ |
| 2 | 2026-12-02 14:07 | 2 | 3,894 | 27.9% | 3,183 | ✓ |
| 3 | 2026-12-02 20:07 | 3 | 3,895 | 27.9% | 3,184 | ✓ |
| 4 | 2026-12-03 08:07 | 4 | 3,894 | 27.9% | 3,183 | ✓ |
| 5 | 2026-12-03 14:07 | 5 | 3,895 | 27.9% | 3,183 | ✓ |
| 6 | 2026-12-03 20:07 | 6 | 3,898 | 27.9% | 3,185 | ✓ |
| 7 | 2026-12-04 08:07 | 7 | 3,893 | 27.9% | 3,182 | ✓ |
| 8 | 2026-12-04 14:07 | 8 | 3,897 | 27.9% | 3,184 | ✓ |
| 9 | 2026-12-04 20:07 | 9 | 3,894 | 27.9% | 3,181 | ✓ |
| 10 | 2026-12-05 08:07 | 10 | 3,897 | 27.9% | 3,183 | ✓ |
| 11 | 2026-12-05 14:07 | 11 | 3,895 | 27.9% | 3,182 | ✓ |
| 12 | 2026-12-05 20:07 | 12 | 3,893 | 27.9% | 3,180 | ✓ |
| 13 | 2026-12-06 08:07 | 13 | 3,899 | 27.9% | 3,184 | ✓ |
| 14 | 2026-12-06 14:07 | 14 | 3,893 | 27.9% | 3,182 | ✓ |
| 15 | 2026-12-06 20:07 | 15 | 3,896 | 27.9% | 3,182 | ✓ |
| 16 | 2026-12-07 08:07 | 16 | 3,894 | 27.9% | 3,180 | ✓ |
| 17 | 2026-12-07 14:07 | 17 | 3,838 | 27.5% | 3,124 | ✓ |
| 18 | 2026-12-07 20:07 | 18 | 3,897 | 27.9% | 3,183 | ✓ |
| 19 | 2026-12-08 08:07 | 19 | 3,896 | 27.9% | 3,182 | ✓ |
| 20 | 2026-12-08 14:08 | 20 | 3,971 | 28.5% | 3,258 | ✓ |
| 21 | 2026-12-08 20:07 | 21 | 3,924 | 28.1% | 3,215 | ✓ |

Runs that started within 60 minutes of the previous run share one observation point. An agent counts as alive at a merged point only if it was alive in every run of that point.

## Feedback contamination

| Excluded as | Records | Share |
|---|---:|---:|
| Revoked feedback | 244 | 0.0% |
| Tags miner-vouch / botcoin | 390,882 | 56.9% |
| Senders with 10+ in one hour (385 senders) | 136,486 | 19.9% |
| Mutual rating (57,023 owner pairs) | 113,713 | 16.6% |
| Out-of-range values | 1,720 | 0.3% |
| Self-rating | 8 | 0.0% |
| Within clusters or networks (detected across Base, Ethereum and BNB Chain; 3 networks, 928 agents) | 2,235 | 0.3% |
| **Total excluded** | **645,288** | **93.9%** |
| Healthy feedback kept | 41,556 | 6.1% |

## Feedback scores by agent status

| Status | Agents | Rated agents | Feedback records | Scored | Mean score | Perfect-score rate |
|---|---:|---:|---:|---:|---:|---:|
| No endpoint | 1,223,754 | 160,701 | 649,963 | 258,187 | 83.8 | 59.2% |
| Live (stable: A, B, C) | 3,175 | 1,319 | 16,168 | 15,366 | 68.2 | 31.2% |
| Unstable or down | 7,576 | 2,501 | 20,713 | 20,689 | 69.6 | 8.8% |

Scores are on a 0–100 scale; a perfect score is 100. Records tagged miner-vouch or botcoin and values outside 0–100 are not scored. "Live" and "unstable or down" follow the stability rule in methodology.md; "no endpoint" agents were never observed.

## x402 payments (90 days to 2026-12-08 12:00:00 UTC)

| Item | Value |
|---|---:|
| Receiving wallets with x402 payments | 31 |
| Payments | 1,884 |
| Total amount (USDC) | 6,330.23 |
| Share paid by owners or other registered agents | 0.1% |
| Share received by the largest single wallet | 99.2% |

### Third-party payments before the reference time (2026-12-08 12:00:00 UTC)

| Window | Payments | Total (USDC) | Receiving wallets | Receiving agents | Payers |
|---|---:|---:|---:|---:|---:|
| 30 days | 591 | 39.40 | 18 | 24 | 48 |
| 90 days | 1,489 | 6,326.05 | 30 | 41 | 226 |

Third-party payments exclude payers that are the agent's owner, another wallet of the same owner, or any registered agent's wallet (see methodology.md). The table above this one counts all payments. Receiving agents are agents alive in the latest observation run whose agentWallet received a payment (several agents can share one wallet).

See [methodology.md](https://github.com/AgentAuditOffice/agent-audit-office/blob/main/reports/2026-12-09-report-4/methodology.md) for definitions.
