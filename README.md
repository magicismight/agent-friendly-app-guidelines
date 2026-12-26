# Human–Agent UI

Human–Agent UI is a proposed specification for software that a person and an agent use in turns. It defines what each needs to know about the other's work to continue it.

[Draft 0.1](SPEC.md) · [Screenshot example](examples/screenshot.md) · [Issues](https://github.com/magicismight/human-agent-ui/issues)

## Motivation

An agent adds an arrow to a drawing. You move the tip to a different button and ask the agent to change the color. The arrow turns red and jumps back to the first button. The agent edited the copy it had when it last saw the drawing.

A review step lets you approve a proposed edit. In this case you made an edit of your own. The application also needs a way for the agent to notice it.

The aim is for either participant to pick up the work at any point, including after a correction or an interruption. A person should be able to do this in the application they already use. An agent should be able to do it from the state the application exposes, even in a new session.

## Scope

The draft applies to a particular workflow. For example, “annotate a saved screenshot” and “move a previously drawn arrow” make different promises.

[Kiri](https://github.com/magicismight/Kiri) illustrates the first. Each participant can add a mark to the PNG the other saved. The earlier marks are now pixels. Moving the original arrow would require the drawing to retain it as an editable object.

A workflow can use the same controls for both participants or expose an additional interface. The [requirements](SPEC.md#requirements) address what happens when control changes hands. They leave the choice of interface and file format to the application.

## Background

[Mixed-initiative interfaces](https://www.microsoft.com/en-us/research/publication/principles-mixed-initiative-user-interfaces/) have a long history in human–computer interaction. Horvitz described how direct manipulation and automated assistance can work together in 1999. Later [guidelines for human–AI interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/) included support for correcting a system's mistakes.

[Affora](https://arxiv.org/abs/2609.19125) studies how people and computer-use agents interpret the same interface. [WebMCP](https://webmachinelearning.github.io/webmcp/) gives web applications a way to expose actions to agents. This proposal addresses a question that arises with either approach. After one participant changes something, how can the next one tell which version to use?

## Trying the draft

Choose a workflow and run the [interaction tests](SPEC.md#interaction-tests). An [issue](https://github.com/magicismight/human-agent-ui/issues/new) with the steps, expected result and observed behavior is especially useful when two implementations interpret a requirement differently.

The [example](examples/screenshot.md) includes a small Python checker and a recorded sequence of simulated edits.
