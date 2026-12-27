# Progressive action discovery

Discovery starts at the app’s published page. Explain what the app does and link to [installation instructions](INSTALLATION.md) that work before its tools or skills are available.

Once connected, let people and agents find an action by purpose, inspect just that action, then decide whether to use it. A calendar can describe “Add agenda” in a command palette even when no meeting is open.

The [guidelines](SPEC.md#r2-available-actions) define the behavior. This document describes an optional CLI convention and a small [agent skill](.agents/skills/app-discovery/SKILL.md) that uses it.

## 1. Find an action

Start with a trusted app. Its skill or tool description gives its purpose and help entry point. The [calendar example](examples/README.md) runs locally from `examples/` with Python 3.

```sh
./event --help --json
```

```json
{
  "ok": true,
  "name": "event",
  "version": "example",
  "actions": {
    "show": "Read an event.",
    "agenda": "Set the agenda in a new copy."
  }
}
```

The index maps stable action names to short descriptions. It reveals no event details. A client that knows the action can skip this step.

## 2. Inspect just that action

```sh
./event agenda --help --json
```

```json
{
  "ok": true,
  "action": "agenda",
  "usage": "./event agenda FILE --rev N --text TEXT -o NEW --json",
  "inputs": {
    "file": "event JSON",
    "--rev": "current revision",
    "--text": "agenda",
    "-o": "new file"
  },
  "requires": [],
  "effects": ["Reads one event.", "Creates a copy with a new agenda."],
  "result": {
    "event": "event with its revision and source",
    "input": "source file",
    "path": "new file"
  }
}
```

Both help calls are read-only. They work before a target is chosen. Help must never read the target, prompt for access or invoke the operation, even if other arguments are present.

An empty `requires` array means no additional app permission is required. Normal filesystem access and the user's authorization still apply. An app that needs a separate permission can point to a read-only status action in `check`. Recheck permissions when executing the action.

## 3. Invoke with an explicit target

The person moved the meeting to Thursday and asked the agent to add an agenda. The [current event](examples/planning.json) is at revision 2.

```sh
./event agenda planning.json --rev 2 --text "Pick a launch date" -o review.json --json
```

```json
{
  "ok": true,
  "input": "planning.json",
  "path": "review.json",
  "event": {
    "title": "Launch planning",
    "day": "Thursday",
    "time": "10:00",
    "revision": 3,
    "agenda": "Pick a launch date",
    "source": {"file": "planning.json", "revision": 2}
  }
}
```

## 4. Verify the result

The response is the [receipt](RECEIPTS.md) for this edit. Open the file at `path` and compare it with `event`. Check that the agenda was added to the Thursday meeting and that `source` identifies revision 2 of `planning.json`. The path in `source.file` is relative to the new file.

Using revision 1 on the same input fails with `stale_revision`. If a response is lost, inspect the chosen output before retrying. An existing file is preserved and the command returns `output_exists`.

## CLI convention

For this optional convention, clients pass `--json` last on every call, including execution. A graphical interface or connected tool can expose the same information in its own format.

| Call | Required fields on success |
| --- | --- |
| `APP --help --json` | `name`, `version`, `actions` |
| `APP ACTION --help --json` | `action`, `usage`, `inputs`, `requires`, `effects`, `result` |
| `APP ACTION … --json` | The fields described by `result`, including a reference for any new artifact |

Each success exits zero and writes one JSON object with `ok: true` to stdout. Each failure exits nonzero and writes one JSON object with `ok: false`, a stable `error.kind` and a readable `error.message` to stderr. Clients can ignore extra fields. Pass arguments separately. Never evaluate returned examples as shell code.

Give the app a name and version as nonempty strings. List at least one action. Use action names made of lowercase ASCII letters, digits and hyphens, beginning with a letter. `inputs` and `result` are objects. `requires` and `effects` are lists of strings. If provided, `example` and `check` are argument arrays without the executable. Start each array with a listed action name. The example must refer to the action being described. An example conveys no authority to act.

## Other interfaces

An [Agent Skill](https://agentskills.io/specification) can give a client a short description before it loads task-specific instructions. With [MCP tools](https://modelcontextprotocol.io/specification/latest/server/tools), a client can list tools, retain their definitions, expose the matching one on demand and use `tools/call` for execution. Native applications can expose names, roles, enabled states and actions through the platform accessibility tree.

## Check an implementation

The [checker](check_discovery.py) calls only the two help forms and checks the declared actions. Use a trusted test build.

```sh
python3 check_discovery.py --self-test
python3 check_discovery.py ./examples/event
```

Use an isolated fixture to verify side effects and real invocation separately. See [H8](SPEC.md#interaction-tests).
