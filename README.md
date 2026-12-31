# Agent Audit Office — ERC-8004 agents on Base, Ethereum and BNB Chain

This repository rates AI agents registered with ERC-8004 (agent0) on Base, Ethereum and BNB Chain (from Report #3; Report #1 and #2 cover Base only). Each agent is checked automatically for three things: **whether its endpoints actually work**, **whether third parties actually pay it**, and **whether its feedback is inflated**. The result is a grade of A, B, C, or Not rated. Grade A requires verified x402 payments and is currently available on Base only.

## Grades at a glance

| Grade | Meaning |
|---|---|
| **A** | Stable, and paid via x402 by at least 3 distinct third parties in the last 90 days |
| **B** | Stable, and has a paid (x402) endpoint or healthy feedback from at least 3 distinct senders |
| **C** | Stable, with no further evidence |
| **Not rated** | Unstable, down, or no endpoint |

See [methodology.md](methodology.md) for the full method.

## Contents

| File | Description |
|---|---|
| [results/ratings_A.csv](results/ratings_A.csv) | Latest report: agents graded A (name, endpoints, description, evidence, notes) |
| [results/summary.md](results/summary.md) | Latest report: aggregate figures (counts per grade, liveness rates, feedback contamination, payments) |
| [results/ratings_A.png](results/ratings_A.png) | Latest report: Grade A list (image) |
| [reports/](reports/) | Every report, one folder each, kept unchanged after publication |
| [methodology.md](methodology.md) | Current method. Each report folder keeps the version used for that report |

- Only Grade A agents are listed individually. Agents graded B, C or Not rated appear only as counts in summary.md.
- Ratings are automated, based on public on-chain data and HTTP requests to each endpoint. They are not investment or trading advice.
- Please report errors through GitHub Issues or to contact@agentauditoffice.com.

## Reports

Each report is published in its own folder under `reports/` and is not changed afterwards. `results/` always holds a copy of the latest report.

<!-- REPORTS:START -->
| Report | Published | Reference time (UTC) | Grade A | Files |
|---:|---|---|---:|---|
| #7 | 2026-12-30 | 2026-12-29 12:00 | 14 | [reports/2026-12-30-report-7/](reports/2026-12-30-report-7/) |
| #6 | 2026-12-23 | 2026-12-22 12:00 | 14 | [reports/2026-12-23-report-6/](reports/2026-12-23-report-6/) |
| #5 | 2026-12-16 | 2026-12-15 12:00 | 11 | [reports/2026-12-16-report-5/](reports/2026-12-16-report-5/) |
| #4 | 2026-12-09 | 2026-12-08 12:00 | 15 | [reports/2026-12-09-report-4/](reports/2026-12-09-report-4/) |
| #3 | 2026-12-02 | 2026-12-01 12:00 | 15 | [reports/2026-12-02-report-3/](reports/2026-12-02-report-3/) |
| #2 | 2026-11-25 | 2026-11-24 12:00 | 14 | [reports/2026-11-25-report-2/](reports/2026-11-25-report-2/) |
| #1 | 2026-11-18 | 2026-11-17 12:00 | 14 | [reports/2026-11-18-report-1/](reports/2026-11-18-report-1/) |
<!-- REPORTS:END -->


Each report folder contains the methodology as it stood at publication (methodology.md in that folder).

## API and MCP

Free and read-only, with no sign-up, API key or cookies. Every response includes the report, its reference time (`as_of`), the methodology link and the license.

REST API (`https://api.agentauditoffice.com`):

| Request | Returns |
|---|---|
| `GET /v1/agents/{chainId}:{agentId}` (e.g. `/v1/agents/8453:45250`) | Grade A details, or `"status": "not_listed"` |
| `GET /v1/grade-a` | All Grade A agents |
| `GET /v1/summary` | Report figures |

Only Grade A agents are listed individually. Any other valid ID returns `not_listed`; not being listed does not mean an agent is untrustworthy. Malformed IDs return HTTP 400. Responses are cached and requests are rate-limited per IP.

MCP server (Streamable HTTP) at `https://api.agentauditoffice.com/mcp`, with read-only tools `lookup_agent`, `list_grade_a` and `get_report_summary`:

```json
{
  "mcpServers": {
    "agent-audit-office": { "type": "http", "url": "https://api.agentauditoffice.com/mcp" }
  }
}
```

### Grade A badge

Agents on the Grade A list can show a badge:

| Request | Returns |
|---|---|
| `GET /v1/badge/{chainId}:{agentId}.svg` | SVG badge for a Grade A agent. Any other valid ID returns HTTP 404 with no badge and no grade |
| `GET /v1/badge/{chainId}:{agentId}` | Snippet generator: the badge URL plus ready-to-paste Markdown and HTML (Grade A only; other IDs return 404) |

The badge always reflects the latest report. If an agent is not Grade A in a later report, its badge URL returns 404. Malformed IDs return HTTP 400. The badge links to the agent's own row on the Grade A list at agentauditoffice.com, so readers can check it.

Markdown (replace the ID with your own):

```markdown
[![AAO Grade A](https://api.agentauditoffice.com/v1/badge/8453:{agentId}.svg)](https://agentauditoffice.com/#a-8453-{agentId})
```

HTML:

```html
<a href="https://agentauditoffice.com/#a-8453-{agentId}"><img src="https://api.agentauditoffice.com/v1/badge/8453:{agentId}.svg" alt="AAO Grade A" width="206" height="56"></a>
```

Or ask the API for both:

```
curl https://api.agentauditoffice.com/v1/badge/8453:{agentId}
```

### Self-Audit (paid, for an agent's own owner)

The ERC-8004 owner of an agent on Base can see that agent's own diagnostics from the latest report for 1 USDC, paid with x402: its grade, which conditions it met, per-run endpoint results, feedback totals and the payments counted toward Grade A. Paying never changes a grade, and nothing about other agents is shown. See [agentauditoffice.com/self-audit](https://agentauditoffice.com/self-audit/) and [methodology.md](methodology.md) section 8.

**Over MCP.** AI agents can use the same Self-Audit at `https://audit.agentauditoffice.com/mcp`, with two tools:

- `lookup_agent_grade`, for a Base ERC-8004 agent (8453:`{agentId}`): Returns the public Grade A details if the agent is Grade A, otherwise status "not_listed". Free; no key needed. Read-only.
- `self_audit_diagnostics`: Paid Self-Audit (1 USDC on Base, paid with x402) for an ERC-8004 agent on Base that you own. Returns your agent's diagnostics from the latest published AAO report: its grade, the published grade conditions and its observation details. An agent not observed in the report gets a free answer; otherwise the tool asks for an x402 payment of exactly 1 USDC to the AAO Treasury. AAO never holds your keys.

Paying never changes a grade, the rules or the data used. Grade A means the agent met AAO's published criteria in that report; it is not a guarantee of safety or quality.

```json
{
  "mcpServers": {
    "agent-audit-office-self-audit": { "type": "http", "url": "https://audit.agentauditoffice.com/mcp" }
  }
}
```

## License

The data and documents are licensed under [CC BY 4.0](LICENSE). Please credit "Agent Audit Office (AAO)".

日本語版: [README.ja.md](README.ja.md) · [methodology.ja.md](methodology.ja.md)
