# Vulnerability Triage Agent

> Turns a raw vulnerability scan into the short list you can actually get burned by — not the 4,000-line report nobody reads.

**Agent 1 of 7 in a security-automation series** — a reasoning layer between the security tools you already run and the team that has to act on their output. Read the full writeup: *Your Scanner Found 4,000 Things. Twelve of Them Matter.* (Medium — link in profile).

Status: **reference architecture + runnable skeleton.** The five-stage pattern, the prompts, and the integration points are real and complete; the scanner/ticketing clients are stubbed for you to point at your own tools and credentials.

---

## The problem

Every VM team runs the same treadmill: the scanner drops a few thousand findings, and someone spends the better part of a week deciding which ones are real. This agent wraps the scanner — Nessus, Qualys, OpenVAS — with a reasoning layer that enriches each finding with asset criticality, internet exposure, and real-world exploit signal (EPSS, CISA KEV), then files only what's genuinely exploitable.

## Architecture

![Vulnerability Triage Agent architecture](docs/10-triage-architecture.png)

*Architecture: scanner → triage agent (enriched with CMDB, exposure data, EPSS/KEV) → Jira / suppressed store / Slack.*

![Vulnerability Triage Agent architecture](docs/11-cvss-vs-reachability.png)

*Why context wins: CVSS ranks by severity alone; reachability ranks by what an attacker can actually reach.*

## How it works

1. **Trigger** — A scheduled or on-demand scan completes.
2. **Collect** — The scanner (Nessus / Qualys / OpenVAS) emits structured results.
3. **Reason** — The agent enriches each finding with asset criticality (CMDB), internet exposure, and exploit likelihood (EPSS / CISA KEV), then separates exploitable paths from noise.
4. **Act** — Exploitable findings become Jira tickets with severity, exploit path, and evidence. Everything else is suppressed — with its reasoning logged, never silently dropped.
5. **Gate & loop** — A Slack summary fires for anything critical. The next scheduled scan repeats the same enrichment automatically.

## Getting started

### Prerequisites

- Python 3.11+
- An Anthropic API key ([console.anthropic.com](https://console.anthropic.com))
- Access credentials for the tools this agent wraps (see **Configuration** below)

### Installation

```bash
git clone https://github.com/chadaravi/vuln-triage-agent.git
cd vuln-triage-agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### Configuration — where the LLM API key goes

Copy the example environment file and fill in your own values:

```bash
cp .env.example .env
```

Open `.env` and set:

```
ANTHROPIC_API_KEY=sk-ant-...
SCANNER_API_URL=...
SCANNER_API_KEY=...
CMDB_API_URL=...
JIRA_API_TOKEN=...
SLACK_WEBHOOK_URL=...
```

| Variable | Purpose |
|---|---|
| `ANTHROPIC_API_KEY` | LLM reasoning calls (finding enrichment + exploitability judgment) |
| `SCANNER_API_URL` | Nessus / Qualys / OpenVAS API endpoint |
| `SCANNER_API_KEY` | Credential for the scanner API |
| `CMDB_API_URL` | Asset criticality / ownership source |
| `JIRA_API_TOKEN` | For filing confirmed findings |
| `SLACK_WEBHOOK_URL` | For critical-finding summaries |

`ANTHROPIC_API_KEY` is the only value required to run the agent's reasoning step end to end against sample/mock data. The rest connect it to your real tools. **`.env` is already in `.gitignore` — never commit it.** For CI, set the same names as encrypted secrets in your pipeline (GitHub Actions → repo Settings → Secrets and variables → Actions).

### Usage

```bash
python src/agent.py --scan-id 2026-07-29-nightly --output tickets/
```

See `src/agent.py` for the entry point and `src/stages/` for each of the five stages, implemented as separate, testable functions.

## Repository structure

```
vuln-triage-agent/
├── src/
│   ├── agent.py            # CLI entry point, wires the five stages together
│   └── stages/
│       ├── trigger.py      # what starts a run
│       ├── collect.py      # calls the underlying scanner/tool
│       ├── reason.py       # the LLM reasoning step — uses ANTHROPIC_API_KEY
│       └── act.py          # ticket filing / PR comments / alerts
├── docs/
│   └── *.png               # architecture diagrams referenced above
├── .env.example
├── requirements.txt
├── LICENSE
└── README.md
```

## Roadmap

- [x] Five-stage architecture and prompts
- [x] CLI skeleton with mock data path
- [ ] Live integration wiring for the tools listed in Configuration
- [ ] Baseline / suppression persistence (file-backed → swap for a real store)
- [ ] Test suite against recorded fixtures

## Part of the series

This agent shares one architecture with six others — trigger, collect, reason, act, gate & loop — applied to a different security tool each time:

1. [vuln-triage-agent](https://github.com/chadaravi/vuln-triage-agent)
2. [threat-model-agent](https://github.com/chadaravi/threat-model-agent)
3. [dast-agent](https://github.com/chadaravi/dast-agent)
4. [sast-agent](https://github.com/chadaravi/sast-agent)
5. [sbom-agent](https://github.com/chadaravi/sbom-agent)
6. [container-risk-agent](https://github.com/chadaravi/container-risk-agent)
7. [iac-blast-radius-agent](https://github.com/chadaravi/iac-blast-radius-agent)

## License

MIT — see [LICENSE](LICENSE).
