# Progressive action discovery

An agent that needs one action should be able to learn how to call it without loading the entire application manual. The same applies when a person opens a menu and inspects a command.

The [guidelines](SPEC.md#r2-available-actions) define the behavior. This document describes an optional CLI convention and a small [agent skill](.agents/skills/app-discovery/SKILL.md) that uses it.

## 1. Find an action

Start with a trusted app. Its skill or tool description gives the name, purpose and help entry point.

```sh
kiri --help --json
```

```json
{
  "ok": true,
  "name": "kiri",
  "version": "1.5",
  "actions": {
    "annotate": "Add marks to a PNG.",
    "capture": "Capture a window or region.",
    "displays": "List display IDs, bounds and scales.",
    "status": "Check screen access and agent settings.",
    "windows": "Find a window by app name."
  }
}
```

The index maps stable action names to short descriptions. It contains no window titles, file contents or credentials. A client that already knows the action can skip this step.

## 2. Inspect just that action

```sh
kiri annotate --help --json
```

The example below omits optional fields.

```json
{
  "ok": true,
  "action": "annotate",
  "usage": "kiri annotate FILE.png --marks JSON [-o NEW.png]",
  "inputs": {
    "input": "PNG path",
    "required": {"--marks": "array or -"},
    "optional": {"--output": "new PNG"}
  },
  "requires": [],
  "effects": ["Reads a PNG.", "Creates a new PNG."],
  "result": {
    "input": "source PNG path",
    "path": "absolute PNG path",
    "width": "pixels",
    "height": "pixels",
    "marks": "count"
  }
}
```

Both help calls are read-only. They work before any target is chosen. Help must never read the target, prompt for access or invoke the operation, even if other arguments are present.

An empty `requires` array means no additional app permission is required. Normal filesystem access and the user's authorization still apply. Live capture lists `screenCapture` and `agentEnabled`. Its optional `check` field points to `["status"]`, a separate read-only check. Permission state can change between the check and the call.

For complex inputs, offer a smaller topic. In Kiri, `kiri help marks` lists supported marks and `kiri help marks rect` describes just the rectangle.

## 3. Invoke with an explicit target

Use the [sample PNG](site/original.png) in an empty directory. This example assumes the person asked to highlight **Open Image…**. The box is measured in original pixels from the top left.

```sh
kiri annotate original.png --marks '[{"type":"rect","rect":[80,90,140,44]}]' -o review.png
```

```json
{
  "ok": true,
  "input": "/work/original.png",
  "path": "/work/review.png",
  "width": 300,
  "height": 240,
  "marks": 1
}
```

Open [review.png](site/review.png) and add a note. Retain the input if you might want to redraw the rectangle. Repeating the example with the same output path fails with `output_exists` and leaves the file intact.

## CLI convention

| Call | Required fields on success |
| --- | --- |
| `APP --help --json` | `name`, `version`, `actions` |
| `APP ACTION --help --json` | `action`, `usage`, `inputs`, `requires`, `effects`, `result` |
| `APP ACTION … --json` | The fields described by `result`, including a reference for any new artifact |

For this convention, each success exits zero and writes one JSON object with `ok: true` to stdout. Each failure exits nonzero and writes one JSON object with `ok: false`, a stable `error.kind` and a readable `error.message` to stderr. A client may ignore extra fields. Pass arguments separately. Never evaluate returned examples as shell code.

Give the app a name and version as nonempty strings. List at least one action. Use action names made of lowercase ASCII letters, digits and hyphens, beginning with a letter. `inputs` and `result` are objects. `requires` and `effects` are lists of strings. If provided, `example` and `check` are argument arrays without the executable. Start each array with a listed action name. The example must refer to the action being described. An example conveys no authority to act.

## Other interfaces

An [Agent Skill](https://agentskills.io/specification) can give a client a short description before it loads task-specific instructions. With [MCP tools](https://modelcontextprotocol.io/specification/latest/server/tools), a client can list tools, retain their definitions, expose the matching one on demand and use `tools/call` for execution. Native applications can expose names, roles, enabled states and actions through the platform accessibility tree.

## Check an implementation

The [checker](check_discovery.py) calls only the two help forms and checks the declared actions. Use a trusted test build.

```sh
python3 check_discovery.py --self-test
python3 check_discovery.py /path/to/trusted-app
```

Use an isolated fixture to verify side effects and real invocation separately. See [H8](SPEC.md#interaction-tests).
