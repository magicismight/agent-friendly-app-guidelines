# Agent-Friendly App Guidelines

Design apps where people and software agents can pick up each other’s work.

[Website](https://magicismight.github.io/agent-friendly-app-guidelines/) · [Draft](SPEC.md) · [Action discovery](DISCOVERY.md) · [Agent skill](.agents/skills/app-discovery/SKILL.md) · [Examples](examples/README.md)

## Why?

You move a meeting from Tuesday to Thursday. Then you ask your agent to add an agenda. The agenda appears, but the meeting moves back to Tuesday.

The agent saved an old copy. A calendar can prevent this by showing the conflict or applying the agenda to the latest version and showing what changed.

## Guidelines

1. **Identify the target.** Make it clear which object and version an action will affect.
2. **Reveal actions progressively.** List what’s available. Explain inputs, permissions and effects on demand.
3. **Return a usable result.** Let the next participant find the input and continue from the output.
4. **Protect newer work.** Detect stale edits and make retries safe.
5. **Respect permissions.** Keep approval tied to the action the person reviewed.
6. **Support recovery.** Preserve a way back and report what actually changed.

## Start with one action

A person can find a command in a menu and inspect its options. Give the agent the same opportunity to discover one action at a time.

In the [calendar example](examples/README.md), you have already moved the meeting to Thursday. The agent finds the agenda action, checks its effects and applies it to your revision. Run these commands from `examples/` with Python 3.

```sh
./event --help --json
./event agenda --help --json
./event agenda planning.json --rev 2 --text "Pick a launch date" -o review.json
```

The first two calls only read help. The third creates a new file. Open it and check that the meeting is still on Thursday. The same principles apply to native controls, web apps and tools.

## Try the draft

Give the result to someone without the chat history. Can they find the right version, edit it and hand it back? Run the [interaction tests](SPEC.md#interaction-tests) in both directions. If the handoff fails, [open an issue](https://github.com/magicismight/agent-friendly-app-guidelines/issues/new) with the steps, expected behavior and a redacted example.

This is an independent proposal. See the [background](BACKGROUND.md) and [website source](docs/).

## License

The guidelines, examples and code are available under the [MIT license](LICENSE). The Newsreader font uses the [SIL Open Font License 1.1](docs/OFL.txt).
