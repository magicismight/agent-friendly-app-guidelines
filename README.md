# Agent-Friendly App Guidelines

**One app. Two interfaces.**<br>
A GUI for humans. A CLI for agents.

[Website](https://magicismight.github.io/agent-friendly-app-guidelines/) · [Draft](SPEC.md) · [Agent skill](.agents/skills/app-discovery/SKILL.md) · [Examples](examples/README.md)

## Why?

You move a meeting from Tuesday to Thursday. Your agent adds an agenda using an old copy. The agenda appears, but the meeting moves back to Tuesday.

A good handoff works both ways. Your agent sees the new time and adds the agenda. You open the updated meeting, add a room and hand it back. Neither of you needs the chat history.

Give agents tools they can call directly, such as a CLI command or an API. Keep the output easy to understand. Can the agent tell what happened, where to find the result and what to do next? A short message, a table or JSON can all work.

## From discovery to receipt

Start with a fresh session and the app’s public link. Can the agent take a task all the way through?

| Stage | What the app provides |
| --- | --- |
| [Discovery](DISCOVERY.md) | A clear purpose, supported platforms, requirements and a trusted way to get started. |
| [Installation](INSTALLATION.md) | One way for an agent to check prerequisites, set up the app and verify access. Involve the person only for steps that need them, such as a system permission. |
| [Use](SPEC.md#requirements) | A way for each participant to inspect and invoke the actions they’re allowed to use. |
| [Receipt](RECEIPTS.md) | A way to verify what changed, find the result and recover from an interruption. |

## Seven guidelines

1. **Identify the target.** Show which object and revision an action will affect.
2. **Reveal actions progressively.** List actions by purpose. Explain one action’s inputs, permissions and effects on demand.
3. **Return a verifiable result.** Give the caller a [receipt](RECEIPTS.md) they can use to check what changed. When a person needs to act, [take them to the right place in the app](SPEC.md#human-handoff) and let the agent check the outcome.
4. **Protect newer work.** Show conflicts and make retries safe.
5. **Respect permissions.** Enforce each participant’s permissions. Keep approval tied to the action reviewed.
6. **Support recovery.** Make edits reversible where possible. Flag irreversible effects before they happen.
7. **Make the app configurable.** Let people and agents [change individual settings](SPEC.md#r7-configurability) within their permissions and verify what takes effect. Check permissions again for undo and reset. Leave system permission decisions to the person.

## Start with one action

Pick an action people already use. Can an agent find it, check what it does and leave the next step to a person? Try the reverse, too.

The [calendar example](examples/README.md) uses a small CLI. Run it from `examples/` with Python 3.

```sh
./event --help
./event agenda --help
./event agenda planning.json --rev 2 --text "Pick a launch date" -o review.json
```

The first two calls only read help. The third creates `review.json` and returns a plain-text receipt.

```text
Saved review.json (revision 3)
Title    Launch planning
Day      Thursday
Time     10:00
Agenda   Pick a launch date
Source   planning.json (revision 2)
```

Run `./event show review.json` to verify the agenda and the Thursday meeting time. This CLI also offers `--json` for scripts. The guidelines require no particular output format.

## Try the draft

Run the [interaction tests](SPEC.md#interaction-tests) on one workflow. The [conformance rules](SPEC.md#conformance) explain what evidence to collect. If a handoff fails, [open an issue](https://github.com/magicismight/agent-friendly-app-guidelines/issues/new) with the steps, expected behavior and a redacted example.

This is an independent proposal. See the [background](BACKGROUND.md) and [website source](docs/).

## License

The guidelines, examples and code are available under the [MIT license](LICENSE). The Newsreader font uses the [SIL Open Font License 1.1](docs/OFL.txt).
