"""Stage 2: Collect — calls the underlying deterministic tool and returns structured results.

This is intentionally the "dumb" stage: no judgment happens here, only detection.
Swap the body of run() for a real client call to your scanner / SAST tool / IaC plan output.
"""
from .trigger import RunContext


def run(ctx: RunContext) -> list[dict]:
    """Return raw findings as a list of dicts. Replace with a real API call.

    TODO: wire this up to your actual tool, e.g.:
        resp = requests.get(os.environ["SCANNER_API_URL"], headers=auth_headers())
        return resp.json()["findings"]
    """
    return _mock_findings()


def _mock_findings() -> list[dict]:
    return [
        {"id": "MOCK-001", "title": "Example finding", "severity": "high", "raw": {}},
    ]
