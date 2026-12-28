"""Check the optional --help --json format on a trusted CLI. This is not a conformance test."""

import argparse
import json
import re
import subprocess
import sys


def read_help(app, *topic):
    reply = subprocess.run(
        [app, *topic, "--help", "--json"], stdin=subprocess.DEVNULL,
        capture_output=True, timeout=10, check=True,
    )
    return json.loads(reply.stdout)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    return isinstance(value, list) and all(map(text, value))


def verify(lookup):
    index = lookup()
    require(isinstance(index, dict) and index.get("ok") is True, "Expected a successful index")
    for key in ("name", "version"):
        require(text(index.get(key)), f"Missing or invalid {key}")
    actions = index.get("actions")
    require(isinstance(actions, dict) and actions, "Expected a nonempty actions object")
    # Validate the entire index before passing any name back to the program.
    for name, purpose in actions.items():
        require(re.fullmatch("[a-z][a-z0-9-]*", name) and text(purpose), "Invalid action or purpose")

    for name in actions:
        detail = lookup(name)
        require(isinstance(detail, dict) and detail.get("ok") is True, f"{name} help failed")
        require(detail.get("action") == name, f"{name} returned a different action")
        require(text(detail.get("usage")), f"{name} needs usage")
        for key in ("inputs", "result"):
            require(isinstance(detail.get(key), dict), f"{name} needs a {key} object")
        for key in ("effects", "requires"):
            require(strings(detail.get(key)), f"{name} needs a {key} list")
        for key in ("example", "check"):
            if key in detail:
                args = detail[key]
                require(strings(args) and args and args[0] in actions, f"{name} has invalid {key}")
                if key == "example":
                    require(args[0] == name, f"{name} gives an example for a different action")
    return {"name": index["name"], "version": index["version"], "actions": sorted(actions)}


def self_test():
    index = dict(ok=True, name="notes", version="1", actions={"open": "Open a note."})
    detail = dict(ok=True, action="open", usage="notes open ID", inputs={"ID": "note"},
                  effects=["Opens the note."], requires=[], result={"id": "note"},
                  example=["open", "7"])
    calls = []

    def lookup(*topic):
        calls.append(topic)
        return detail if topic else index

    verify(lookup)
    require(calls == [(), ("open",)], "Unexpected invocation")
    invalid = [
        (dict(index, actions={"--delete": "Delete notes."}), detail),
        (dict(index, actions={}), detail),
        (index, dict(detail, action="close")),
        (index, dict(detail, usage="")),
        (index, dict(detail, effects="none")),
        (index, dict(detail, requires=None)),
        (index, dict(detail, check=["missing"])),
        (index, dict(detail, example="notes open 7")),
    ]
    for root, action in invalid:
        try:
            verify(lambda *topic: action if topic else root)
        except ValueError:
            continue
        raise AssertionError("Accepted invalid help")
    return {"accepted": 1, "rejected": len(invalid)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("app", nargs="?", help="path to a trusted executable")
    choice.add_argument("--self-test", action="store_true", help="check in-memory examples only")
    args = parser.parse_args()
    try:
        report = self_test() if args.self_test else verify(lambda *topic: read_help(args.app, *topic))
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(json.dumps({"ok": False, "error": str(error)}), file=sys.stderr)
        return 1
    print(json.dumps({"ok": True, **report}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
