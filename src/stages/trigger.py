"""Stage 1: Trigger — defines what starts a run and builds the run context."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class RunContext:
    args: Any
    run_id: str = ""
    metadata: dict = field(default_factory=dict)


def start(args) -> RunContext:
    """Build the run context from CLI args (or, in production, from a webhook payload)."""
    # TODO: replace with your real trigger source (webhook, scheduler, CI event).
    return RunContext(args=args, run_id="local-dev-run")
