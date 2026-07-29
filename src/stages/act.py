"""Stage 4: Act — turns a reasoned verdict into a trustworthy, evidence-carrying artifact.

Replace the TODOs with real clients for your ticketing/chat systems.
"""
from .trigger import RunContext


def deliver(ctx: RunContext, reasoned: list[dict]) -> None:
    confirmed = [r for r in reasoned if "confirmed" in r["verdict"].lower()]
    suppressed = [r for r in reasoned if r not in confirmed]

    for r in confirmed:
        _file_ticket(r)

    for r in suppressed:
        _log_suppressed(r)

    if confirmed:
        _notify(f"{len(confirmed)} confirmed finding(s) — see tickets for detail.")


def _file_ticket(result: dict) -> None:
    # TODO: replace with a real Jira/GitHub Issues client call.
    print(f"[TICKET] {result['finding'].get('title', result['finding'].get('id'))}")
    print(f"         {result['verdict'][:200]}")


def _log_suppressed(result: dict) -> None:
    # TODO: persist to a real suppressed-findings store with an audit trail.
    print(f"[SUPPRESSED] {result['finding'].get('id')} — reasoning logged, not filed.")


def _notify(message: str) -> None:
    # TODO: replace with a real Slack webhook POST using SLACK_WEBHOOK_URL.
    print(f"[SLACK] {message}")
