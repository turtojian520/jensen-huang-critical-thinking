#!/usr/bin/env python3
import json
import pathlib
import sys

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        payload = {}

    if payload.get("continuationActive"):
        print(json.dumps({"decision": "allow"}))
        return

    status_file = pathlib.Path("/Users/qinhao/Documents/critical_thinking/jensen-huang-case/.agents/optimization_state.json")
    if not status_file.exists():
        print(json.dumps({
            "decision": "continue",
            "reason": "Optimization loop has not recorded final convergence in .agents/optimization_state.json yet. Continue iterating on contrast, harmonious palette, de-AI-toned slide copy, rich scrim-masked imagery, and The Last Boring Slide transitions."
        }))
        return

    try:
        state = json.loads(status_file.read_text(encoding="utf-8"))
    except Exception:
        state = {}

    if not state.get("converged", False) or state.get("score", 0) < 96.0 or state.get("round", 0) < 2:
        print(json.dumps({
            "decision": "continue",
            "reason": f"Current optimization round={state.get('round', 0)}, score={state.get('score', 0)} (<96.0 target) or converged=False. Continue the optimization loop until all targets pass."
        }))
        return

    print(json.dumps({"decision": "allow"}))

if __name__ == "__main__":
    main()
