# Progressive action discovery

Discovery starts at the app’s published page. Explain what the app does and link to [installation instructions](INSTALLATION.md) that work before its tools or skills are available.

Once connected, let people and agents find an action by purpose, inspect just that action, then decide whether to use it. Give the agent a way to call it directly, such as a CLI command, API method or connected tool.

For a CLI, let the agent supply the target and inputs as arguments in one call. Use the exit status to signal success or failure. Put the outcome and any next step where the agent can find them without searching through logs.

Choose a format that fits the task. A short message can confirm an edit, a table can summarize a batch and JSON can help a script extract individual values. [R2](SPEC.md#r2-available-actions) and [R3](SPEC.md#r3-handoff) leave the format open.

## 1. Find an action

Start with a trusted app. Its [skill](.agents/skills/app-discovery/SKILL.md) or tool description gives its purpose and help entry point. The [calendar example](examples/README.md) runs locally from `examples/` with Python 3.

```sh
./event --help
```

```text
show    Read an event.
agenda  Set the agenda in a new copy.

Run ./event ACTION --help for details.
Add --json at the end for JSON output.
```

The index maps stable action names to short descriptions. It reveals no event details. A client that knows the action can skip this step.

## 2. Inspect just that action

```sh
./event agenda --help
```

```text
./event agenda FILE --rev N --text TEXT -o NEW
Reads FILE at revision N. Creates NEW with TEXT as the agenda.
Requires read access to FILE and permission to create NEW.
Returns the event with its revision and source.
```

Both help calls are read-only. They work before a target is chosen. Help must never read the target, prompt for access or invoke the operation, even if other arguments are present.

If availability depends on a permission, tell the agent how to check it without requesting access. Recheck permissions when executing the action.

## 3. Invoke with an explicit target

The person moved the meeting to Thursday and asked the agent to add an agenda. The [current event](examples/planning.json) is at revision 2.

```sh
./event agenda planning.json --rev 2 --text "Pick a launch date" -o review.json
```

```text
Saved review.json (revision 3)
Title    Launch planning
Day      Thursday
Time     10:00
Agenda   Pick a launch date
Source   planning.json (revision 2)
```

## 4. Verify the result

The response is the [receipt](RECEIPTS.md) for this edit. Run `./event show review.json` in a fresh session. Check that the agenda was added to the Thursday meeting and that the source identifies revision 2 of `planning.json`. The source path is relative to the new file.

Using revision 1 on the same input fails with `stale_revision`. If a response is lost, inspect the chosen output before retrying. An existing file is preserved and the command returns `output_exists`.

## Other interfaces

An [Agent Skill](https://agentskills.io/specification) can give a client a short description before it loads task-specific instructions. With [MCP tools](https://modelcontextprotocol.io/specification/latest/server/tools), a client can list tools, retain their definitions, expose the matching one on demand and use `tools/call` for execution. Native applications can expose names, roles, enabled states and actions through the platform accessibility tree.

## Check an implementation

Give the agent a task in a fresh session with a trusted test build and sample data. Can it find the right action, inspect it safely, invoke it with the intended inputs and verify the result? Try a stale revision too. Can it tell what changed and how to recover? See [H8](SPEC.md#interaction-tests).

## Optional JSON convention for scripts

The example CLI accepts `--json` as the last argument for callers that want structured output. Apps can omit this mode entirely.

| Call | Required fields on success |
| --- | --- |
| `APP --help --json` | `name`, `version`, `actions` |
| `APP ACTION --help --json` | `action`, `usage`, `inputs`, `requires`, `effects`, `result` |
| `APP ACTION … --json` | The fields described by `result`, including a reference for any new artifact |

Each success exits zero and writes one JSON object with `ok: true` to stdout. Each failure exits nonzero and writes one JSON object with `ok: false`, a stable `error.kind` and a readable `error.message` to stderr. Clients can ignore extra fields. Pass arguments separately. Never evaluate returned examples as shell code.

Give the app a name and version as nonempty strings. List at least one action. Use action names made of lowercase ASCII letters, digits and hyphens, beginning with a letter. `inputs` and `result` are objects. `requires` and `effects` are lists of strings. If provided, `example` and `check` are argument arrays without the executable. Start each array with a listed action name. The example must refer to the action being described. An example conveys no authority to act.

An empty `requires` array means no additional app permission is required. Normal filesystem access and the user’s authorization still apply. An app that needs a separate permission can point to a read-only status action in `check`.

The [checker](check_discovery.py) only validates the two JSON help responses for CLIs that opt in. It cannot assess conformance or whether an agent can complete a task. Use a trusted test build.

```sh
python3 check_discovery.py --self-test
python3 check_discovery.py ./examples/event
```
