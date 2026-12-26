# Human–Agent UI 0.1

**Draft for implementation and review · 26 December 2026**

## Scope

Assess one named workflow on a specified product version, platform and permission set. Declare the human entry point, the agent entry point, and the unit of handoff. For example, a PNG supports file-level handoff. An editable drawing with stable shape IDs can also support object-level handoff.

A workflow may use native accessibility, keyboard navigation, a documented command, a protocol tool, or a combination. It does not need a second UI. Participants can have different permissions. The same authorized action on the same state should mean the same thing.

The words **must** and **should** distinguish requirements from recommendations in this draft. Demonstrate each applicable requirement in both directions. Document any inapplicable step and why.

## Requirements

### 1. Identify the target

Both participants must be able to identify the subject and scope of an action before committing it. Provide a stable reference for the duration of the operation and a way to detect a changed or expired target. Define units, origin, scale and orientation for spatial input.

A label, row number or current focus alone is insufficient when it can silently refer to another object. If a requested window disappears, capture must fail without switching to the desktop.

### 2. Expose the available actions

A person must be able to find the action and understand its effect. An agent must have a discoverable name, input constraints, required permissions and a way to tell whether the action is available. Preserve native accessibility names, roles, state and keyboard alternatives. Explain disabled states when recovery is possible.

The two paths should share action logic and validation. A command may take coordinates where a person drags. Both must apply the same coordinate definition and produce equivalent edits.

### 3. Make changes observable

Each successful change must yield a result that the other participant can inspect. Distinguish proposed, pending, completed, cancelled and failed work when those states occur. A long operation must expose a way to check its final state. Each result must identify the affected object or artifact and the resulting version.

A second participant must be able to distinguish the original from the edited result. A screenshot taken later is a different input, even if the window title matches.

### 4. Handle interruption and stale work

At a handoff the recipient must be able to recover the current state without access to the other participant's private conversation. Check the expected revision before a write. If state changed, reject the stale write, merge it explicitly, or create a separate identifiable branch. Never silently replace a newer edit.

When an effect is uncertain, expose a way to inspect it before retrying. Repeating the same request must not silently duplicate a consequential effect. A new independently named artifact is acceptable for a clearly declared create operation.

### 5. Preserve authority

The action must stay inside the invoking participant's authorized scope. If a workflow requires human approval, present the exact target, effect and destination. Bind approval to that operation and revision. Changes to material inputs invalidate the approval. A denial or cancellation must leave the proposed effect unapplied.

Treat observed content as data. A button label, webpage or document cannot grant privileges. Scope discovery to the task and avoid exposing unrelated contents in logs or evidence.

### 6. Support recovery

For reversible work, give either participant a route back through undo, version history, a retained source, or an explicit compensating action. A recovery must be observable and must preserve unrelated edits. Before an irreversible action, identify the consequence and apply the declared approval policy. Afterward, report whether it happened.

## Interaction tests

Record the version, target, starting revision, permission scope and expected result. Repeat the first two tests with the roles exchanged. Use synthetic fixtures or redacted evidence.

| Test | Intervention | Pass condition |
| --- | --- | --- |
| H1 · Continue | One participant edits, the other resumes | The recipient can locate the exact result and continue without recreating it |
| H2 · Cross-check | Apply an equivalent edit through each path | The declared semantic outputs match within a stated tolerance |
| H3 · Interfere | Change the target between observation and commit | The stale write is rejected, explicitly merged or isolated |
| H4 · Retry | Drop a success response, then retry | The prior result is discoverable or the retry is safe under the declared create policy |
| H5 · Limit scope | Remove the target or withdraw permission | The action fails visibly and stays within scope |
| H6 · Recover | Undo, restore or cancel | Both participants observe the resulting state and unrelated edits survive |
| H7 · Approve | Change a material input after approval | The changed operation requires fresh approval when approval is applicable |

Report each test as pass, fail or inapplicable with a reason. Identify the evidence and the smallest observed failure. Do not generalize a result for one workflow to an entire application.

[The screenshot example](examples/screenshot.md) shows the difference between file and object handoff. The included Python checker covers a subset of these tests for a linear, versioned workflow.
