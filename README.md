# Human–Agent UI

**A draft standard for software that people and agents can operate together.**

A person circles an error on a screenshot and asks an agent to explain it. The agent adds a label. The person moves the label, then asks the agent to finish. Which screenshot will the agent edit next?

A confirmation dialog can answer “may I proceed?” It cannot tell the agent that the label moved. A shared interface has to carry identity, current state and results across that handoff.

[Read the v0.1 draft](SPEC.md) · [See a worked example](examples/screenshot.md) · [Run the checks](#try-the-checks)

## Start with one task

Design the human and agent paths side by side. A remote control for a screen full of unlabeled icons still leaves an agent guessing. A powerful API can leave a person equally lost if the UI never shows its changes.

| Design question | For a person | For an agent |
| --- | --- | --- |
| What will change? | Selected image and visible bounds | Target ID, revision and coordinate space |
| What can I do here? | Named controls with enabled states | Available actions, inputs and constraints |
| What did the other participant do? | Updated preview and history | New revision and a result reference |
| Can I safely try again? | See the existing result or retry a failed edit | Read a stable outcome or a specific conflict |
| How do I take over? | Edit, cancel, undo or keep the original | Read current state and resume on the chosen revision |

People can still approve consequential actions. The change is that they can also start a task, change it halfway through, and continue from an agent's result.

## Try the checks

Run with Python 3.10 or later. No packages or credentials are required.

```sh
python3 check.py
python3 check.py --self-test
```

The included trace alternates between a person and an agent. The checker detects a stale edit, an ambiguous target, a duplicate effect, an approval for the wrong revision and a broken recovery. It checks evidence in a trace. A product assessment also requires the [interaction tests](SPEC.md#interaction-tests) against a real build.

## How this fits existing work

[Affora](https://arxiv.org/abs/2609.19125) studies how interface semantics affect human and computer-use workflows. [WAI-ARIA](https://www.w3.org/TR/wai-aria/) defines roles and states for web accessibility. [WebMCP](https://webmachinelearning.github.io/webmcp/) explores exposing page actions to agents. [AG-UI](https://docs.ag-ui.com/introduction) connects agent backends and frontends. [Agent Skills](https://agentskills.io/specification) packages instructions for discovery.

This proposal concentrates on the moment control changes hands. It applies to native apps, websites and command-line tools. It specifies observable behavior and leaves the transport open.

**Status** · Independent proposal, version 0.1. Feedback is most useful as a paired interaction that succeeds on one path and fails on the other.
