"""Stage 3: Reason — the LLM reasoning step. This is where the agent earns its place.

Uses ANTHROPIC_API_KEY (see .env). Everything upstream is deterministic; this stage
is what turns raw tool output into a judgment a human can trust.
"""
import os

import anthropic

from .trigger import RunContext

MODEL = "claude-sonnet-4-6"

SYSTEM_PROMPT = """\
You are a security triage assistant. You are given raw findings from an
automated tool alongside contextual data. Decide, for each finding, whether
it represents genuine risk worth a human's attention, or noise to suppress.

Rules:
- If you don't have enough context to judge a finding, say so explicitly \
  rather than guessing. State exactly what additional context you'd need.
- Every suppressed finding must include your reasoning \u2014 nothing is \
  dropped silently.
- Be concrete: cite the specific factors (exposure, reachability, exploit \
  signal, asset criticality) that drove your decision.
"""


def evaluate(ctx: RunContext, findings: list[dict]) -> list[dict]:
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    results = []
    for finding in findings:
        # TODO: attach real context here (CMDB, exposure data, EPSS/KEV,
        # call-graph reachability, baseline) before sending to the model.
        message = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[{
                "role": "user",
                "content": f"Evaluate this finding and return a verdict "
                            f"(confirmed / suppressed) with reasoning:\n{finding}",
            }],
        )
        results.append({"finding": finding, "verdict": message.content[0].text})
    return results
