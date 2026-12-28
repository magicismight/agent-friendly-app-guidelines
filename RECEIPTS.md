# Action receipts

A receipt lets the caller check what happened to a request. In the [calendar example](DISCOVERY.md#3-invoke-with-an-explicit-target), the saved meeting is the result. The command’s response is the receipt.

## What to return

Use the shortest response or view that lets the agent verify the outcome and decide what to do next. [R3](SPEC.md#r3-handoff) leaves the format open. A sentence can be enough for a single edit.

> Saved “Pick a launch date” as the agenda for Thursday’s Launch planning meeting in review.json (revision 3), based on planning.json (revision 2).

For a batch, a table with one row per target can make partial failures easier to spot. JSON can help a script process the same information.

| Question | Calendar example |
| --- | --- |
| Did the action finish? | The command reports “Saved” after writing the file. |
| Which meeting did it use? | The receipt names `planning.json` at revision 2. |
| What changed? | The copy has a new agenda. The meeting is still on Thursday. |
| Where can I continue? | Open `review.json` at revision 3. |
| What if the edit failed? | `stale_revision` means the app wrote nothing. Read the selected file and review the changes before trying again. |

A calendar window could show “Agenda added to Launch planning” with an **Open copy** action. Give the agent access to the same facts through the saved event, accessible controls or a tool response.

Use stable values for decisions, such as `stale_revision`, and plain language for explanations. If several requests can finish out of order, include a reference that ties each receipt to its request.

## Installation receipts

Report the installed version, entry points and which capabilities passed verification. If setup is incomplete, identify what is blocked, who can resolve it and how to recheck. For example, an agent can verify local drafts while calendar sync waits for the person to sign in. See the [installation check](INSTALLATION.md#fresh-installation-check).

## When the outcome is uncertain

- **Pending.** Return a task reference or show progress until the outcome is known. Acknowledging a request only confirms that it arrived.
- **Partial changes.** If two of three updates succeeded, identify those two and explain how to resume or undo them.
- **Lost response.** Check the affected state or retrieve the receipt before repeating an action. An existing output file alone does not prove which request created it. Follow the [retry rules](SPEC.md#r4-conflicts-and-retries).

## Related interfaces

[MCP tool results](https://modelcontextprotocol.io/specification/latest/server/tools#structured-content) can carry receipt data in `structuredContent`. [A2A tasks](https://a2a-protocol.org/latest/specification/#411-task) expose status and output artifacts that a client can [retrieve by task ID](https://a2a-protocol.org/latest/specification/#313-get-task).
