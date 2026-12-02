# Summary

Generated: 2026-12-01T13:13:20 UTC  
Observation runs: 21 (2026-11-25T0807 – 2026-12-01T2007 JST)  
Reference time: 2026-12-01 12:00:00 UTC (the 90-day payment window ends here)  
Registered agents on Base: 1,232,299

## Grades

| Grade | Agents |
|---|---:|
| A | 15 |
| B | 30 |
| C | 3,134 |
| Not rated (observed) | 7,572 |
| Not rated (no endpoint, not observed) | 1,221,548 |

Only agents graded A are listed individually ([ratings_A.csv](ratings_A.csv)).

Report #3 is the first to cover three chains: Base, Ethereum and BNB Chain. Grade A remains Base-only: we found no verified third-party x402 payment data on Ethereum or BNB Chain, so Grade A is not available there until the conditions in methodology section 7.9 are met. New rules from this report apply to all three chains: clusters and networks are detected across chains, mutual and self-rating are matched across all three registries, revoked feedback is excluded, and endpoints on the block explorers listed in section 7.8 are no longer judged. Candidate lists stay fixed through Report #3 (section 7.4); on Ethereum and BNB Chain they date from 2026-11-21, so agents registered after that date are not yet observed. Before these rules were published, we had seen only aggregate counts for Ethereum and BNB Chain, not grades; they are listed in section 7.11.

Data notes: BNB Chain feedback in our source ends on 2026-11-20; the subgraph shows no indexing errors and current registrations, so we could not confirm whether this reflects inactivity or a data gap. BNB Chain grades depend little on feedback, as 98.4% of its records are excluded. On the day of our data fetch (2026-12-01), the Ethereum subgraph reported indexing errors for a period, so some Ethereum events may be missing. Neither affects the rules applied.

## Ethereum and BNB Chain

From this report, ERC-8004 agents on Ethereum and BNB Chain are rated with the same rules as Base (methodology, section 7). Only Grade A agents are named individually, so these chains appear as counts only.

### Ethereum (chainId 1)

Observation runs: 31 (2026-11-21T2008 – 2026-12-01T2008 JST), observation points: 31  
Registered agents on Ethereum: 56,827

| Grade | Agents |
|---|---:|
| A | not available |
| B | 16 |
| C | 975 |
| Not rated (observed) | 550 |
| Not rated (no endpoint, not observed) | 55,286 |

Grade A is not available on this chain (no verified x402 payment data).

### BNB Chain (chainId 56)

Observation runs: 31 (2026-11-21T2008 – 2026-12-01T2008 JST), observation points: 31  
Registered agents on BNB Chain: 422,365

| Grade | Agents |
|---|---:|
| A | not available |
| B | 14 |
| C | 1,298 |
| Not rated (observed) | 646 |
| Not rated (no endpoint, not observed) | 420,407 |

Grade A is not available on this chain (no verified x402 payment data).

## Liveness (latest run)

Run: 2026-12-01T2007 JST

| | Alive | Judged | Rate |
|---|---:|---:|---:|
| Endpoints | 3,898 | 13,958 | 27.9% |
| Agents | 3,185 | 10,138 | 31.4% |
| MCP | 483 | 4,200 | 11.5% |
| A2A | 632 | 2,285 | 27.7% |
| WEB | 2,715 | 7,297 | 37.2% |
| OASF | 68 | 176 | 38.6% |

## Observation record

Every full observation run (v3 criteria) of Base in this report's observation period. Runs are scheduled three times a day (08:07 / 14:07 / 20:07 JST) and started by a Cloudflare Workers Cron. Rates are over judged endpoints.

| # | Start (JST) | Observation point | Alive endpoints | Rate | Alive agents | Used for these grades |
|---:|---|:---:|---:|---:|---:|:---:|
| 1 | 2026-11-25 08:07 | 1 | 3,928 | 28.1% | 3,215 | ✓ |
| 2 | 2026-11-25 14:07 | 2 | 3,929 | 28.1% | 3,215 | ✓ |
| 3 | 2026-11-25 20:07 | 3 | 3,929 | 28.1% | 3,215 | ✓ |
| 4 | 2026-11-26 08:07 | 4 | 3,931 | 28.2% | 3,217 | ✓ |
| 5 | 2026-11-26 14:07 | 5 | 3,927 | 28.1% | 3,216 | ✓ |
| 6 | 2026-11-26 20:07 | 6 | 3,928 | 28.1% | 3,214 | ✓ |
| 7 | 2026-11-27 08:07 | 7 | 3,904 | 28.0% | 3,190 | ✓ |
| 8 | 2026-11-27 14:07 | 8 | 3,902 | 28.0% | 3,188 | ✓ |
| 9 | 2026-11-27 20:07 | 9 | 3,902 | 28.0% | 3,189 | ✓ |
| 10 | 2026-11-28 08:07 | 10 | 3,903 | 28.0% | 3,188 | ✓ |
| 11 | 2026-11-28 14:07 | 11 | 3,901 | 27.9% | 3,187 | ✓ |
| 12 | 2026-11-28 20:07 | 12 | 3,900 | 27.9% | 3,187 | ✓ |
| 13 | 2026-11-29 08:07 | 13 | 3,899 | 27.9% | 3,187 | ✓ |
| 14 | 2026-11-29 14:07 | 14 | 3,901 | 27.9% | 3,187 | ✓ |
| 15 | 2026-11-29 20:07 | 15 | 3,900 | 27.9% | 3,187 | ✓ |
| 16 | 2026-11-30 08:07 | 16 | 3,900 | 27.9% | 3,186 | ✓ |
| 17 | 2026-11-30 14:07 | 17 | 3,892 | 27.9% | 3,183 | ✓ |
| 18 | 2026-11-30 20:07 | 18 | 3,762 | 27.0% | 3,050 | ✓ |
| 19 | 2026-12-01 08:07 | 19 | 3,887 | 27.8% | 3,178 | ✓ |
| 20 | 2026-12-01 14:08 | 20 | 3,907 | 28.0% | 3,197 | ✓ |
| 21 | 2026-12-01 20:07 | 21 | 3,898 | 27.9% | 3,185 | ✓ |

Runs that started within 60 minutes of the previous run share one observation point. An agent counts as alive at a merged point only if it was alive in every run of that point.

## Feedback contamination

| Excluded as | Records | Share |
|---|---:|---:|
| Revoked feedback | 244 | 0.0% |
| Tags miner-vouch / botcoin | 390,879 | 56.9% |
| Senders with 10+ in one hour (385 senders) | 136,483 | 19.9% |
| Mutual rating (57,023 owner pairs) | 113,713 | 16.6% |
| Out-of-range values | 1,720 | 0.3% |
| Self-rating | 8 | 0.0% |
| Within clusters or networks (detected across Base, Ethereum and BNB Chain; 3 networks, 928 agents) | 2,235 | 0.3% |
| **Total excluded** | **645,282** | **94.0%** |
| Healthy feedback kept | 41,427 | 6.0% |

## Feedback scores by agent status

| Status | Agents | Rated agents | Feedback records | Scored | Mean score | Perfect-score rate |
|---|---:|---:|---:|---:|---:|---:|
| No endpoint | 1,221,548 | 160,685 | 649,831 | 258,058 | 83.8 | 59.2% |
| Live (stable: A, B, C) | 3,179 | 1,320 | 16,168 | 15,366 | 68.2 | 31.2% |
| Unstable or down | 7,572 | 2,499 | 20,710 | 20,686 | 69.6 | 8.8% |

Scores are on a 0–100 scale; a perfect score is 100. Records tagged miner-vouch or botcoin and values outside 0–100 are not scored. "Live" and "unstable or down" follow the stability rule in methodology.md; "no endpoint" agents were never observed.

## x402 payments (90 days to 2026-12-01 12:00:00 UTC)

| Item | Value |
|---|---:|
| Receiving wallets with x402 payments | 31 |
| Payments | 2,158 |
| Total amount (USDC) | 7,619.26 |
| Share paid by owners or other registered agents | 0.1% |
| Share received by the largest single wallet | 99.3% |

### Third-party payments before the reference time (2026-12-01 12:00:00 UTC)

| Window | Payments | Total (USDC) | Receiving wallets | Receiving agents | Payers |
|---|---:|---:|---:|---:|---:|
| 30 days | 592 | 40.36 | 18 | 23 | 49 |
| 90 days | 1,720 | 7,613.99 | 30 | 40 | 243 |

Third-party payments exclude payers that are the agent's owner, another wallet of the same owner, or any registered agent's wallet (see methodology.md). The table above this one counts all payments. Receiving agents are agents alive in the latest observation run whose agentWallet received a payment (several agents can share one wallet).

See [methodology.md](https://github.com/AgentAuditOffice/agent-audit-office/blob/main/reports/2026-12-02-report-3/methodology.md) for definitions.
