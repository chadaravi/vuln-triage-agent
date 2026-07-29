"""
Vulnerability Triage Agent
Turns a raw vulnerability scan into the short list you can actually get burned by — not the 4,000-line report nobody reads.

Entry point for the agent. Wires the five-stage pattern together:
trigger -> collect -> reason -> act -> (gate & loop is handled by whatever
schedules/re-triggers this script -- see README "Gate & loop").
"""
import argparse
import os
import sys

from dotenv import load_dotenv
from stages import trigger, collect, reason, act

load_dotenv()

REQUIRED_ENV = ["ANTHROPIC_API_KEY"]


def check_env():
    missing = [v for v in REQUIRED_ENV if not os.getenv(v)]
    if missing:
        print(f"Missing required environment variable(s): {', '.join(missing)}", file=sys.stderr)
        print("Copy .env.example to .env and fill in your values.", file=sys.stderr)
        sys.exit(1)


def run(args: argparse.Namespace) -> None:
    check_env()

    ctx = trigger.start(args)
    raw_findings = collect.run(ctx)
    reasoned = reason.evaluate(ctx, raw_findings)
    act.deliver(ctx, reasoned)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Vulnerability Triage Agent")
    p.add_argument("--scan-id", required=True)
    p.add_argument("--output", required=False)
    return p


if __name__ == "__main__":
    parser = build_parser()
    run(parser.parse_args())
