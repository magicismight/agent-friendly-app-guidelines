"""Verify a linear, two-participant trace. No action in the trace is executed."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys


def check(trace):
    target = trace["target"]
    history = [trace["initial"]]
    requests, hands, seen, evidence = {}, set(), {}, set()
    approval = last_writer = None
    if not isinstance(target, str) or not target or not isinstance(history[0], dict):
        raise ValueError("Expected a named target and an initial object")

    for i, event in enumerate(trace["events"], 1):
        def require(ok, why):
            if not ok:
                raise ValueError(f"Event {i} • {why}")

        who, op = event["actor"], event["op"]
        rev = len(history) - 1
        require(who in ("human", "agent"), "unknown actor")
        require(event.get("target") == target, "missing or different target")
        require(type(event["revision"]) is int, "revision must be an integer")
        if op in ("edit", "restore"):
            require(event["base"] == rev, "stale write")
            require(event["revision"] == rev + 1, "missing or duplicate effect")
            if last_writer and last_writer != who:
                require(seen.get(who) == rev, "handoff without reading the current state")
                hands.add((last_writer, who))
            if op == "edit":
                key = event["id"]
                require(bool(key) and key not in requests, "reused action ID")
                require(isinstance(event["set"], dict) and event["set"], "expected a change")
                requests[key] = (who, rev, event["set"], rev + 1)
                history.append({**history[-1], **event["set"]})
            else:
                require(rev > 0 and event["from"] == rev - 1, "restore must undo only the last edit")
                history.append(history[rev - 1])
            approval = None
            last_writer = who
        elif op == "retry":
            request = (who, event["base"], event["set"], event["revision"])
            require(requests.get(event["id"]) == request, "retry changed the input or effect")
        else:
            require(event["revision"] == rev, "incorrect observed revision")
            if op == "read":
                require(event["state"] == history[-1], "observed state differs from the committed state")
                seen[who] = rev
            elif op == "conflict":
                require(0 <= event["base"] < rev, "conflict needs an older base")
            elif op == "approve":
                require(who == "human" and event["action"] == "export", "invalid approval")
                require(seen.get(who) == rev or last_writer == who, "approval without seeing the result")
                approval = (rev, event["destination"])
            elif op == "export":
                require(approval == (rev, event["destination"]), "missing, stale or mismatched approval")
                require(bool(event["result"]), "missing export evidence")
                approval = None
            else:
                raise ValueError(f"Unknown operation {op}")
        evidence.add(op)

    if len(hands) != 2 or not {"retry", "conflict", "restore", "export"} <= evidence:
        raise ValueError("Missing handoff direction or recovery evidence")
    return {"ok": True, "target": target, "revision": len(history) - 1, "events": len(trace["events"])}


def self_test(sample):
    changes = [
        (0, {"target": ""}), (1, {"state": {}}), (4, {"base": 1}),
        (7, {"id": "b"}), (8, {"revision": 5}), (10, {"from": 1}),
        (12, {"revision": 4}), (13, {"destination": "public"}),
    ]
    check(sample)
    for index, patch in changes:
        broken = deepcopy(sample)
        broken["events"][index].update(patch)
        try:
            check(broken)
        except ValueError:
            continue
        raise RuntimeError(f"Accepted an invalid trace at index {index}")
    return {"ok": True, "accepted": 1, "rejected": len(changes)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sample = Path(__file__).parent / "examples" / "trace.json"
    parser.add_argument("file", type=Path, nargs="?", default=sample)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        example = json.loads((sample if args.self_test else args.file).read_text(encoding="utf8"))
        print(json.dumps(self_test(example) if args.self_test else check(example)))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
