# Agent-Friendly App Guidelines

**One app. Two interfaces.**<br>
A GUI for humans. A CLI for agents.

**Draft** · [Discussion](https://github.com/magicismight/agent-friendly-app-guidelines/issues)

This is an independent proposal for review and implementation. The [project overview](README.md) explains its motivation.

## Scope

An agent should be able to discover and perform a task, verify the outcome and hand it back to a person. Either participant should be able to continue from the other’s work.

For desktop apps, prefer a CLI when adding an agent interface. Reuse an existing interface if it already supports the workflow. Conformance depends on behavior. No particular protocol or output format is required.

## Terminology

- A **participant** is the person or the agent operating the application. They can have different permissions.
- An **entry point** is the interface a participant uses to find and perform actions, such as a window, a command line or a tool list.
- A **workflow** is a named task with a defined starting state, set of actions and expected outcome.
- A **target** is the resource an action affects. A **revision** identifies a particular state of the target. A revision can be an immutable file, a version number or another reference that distinguishes states.
- A **setting** is a preference that controls how the application behaves. Its scope determines where a choice applies, such as a device or a profile.
- A **handoff** occurs when one participant continues from the result of the other's action. The **unit of handoff** is the specific item the recipient can act on, such as a meeting, a pending request or an individual shape.
- A **result** is the observable outcome of an action. For an edit it includes the resulting revision.
- A **receipt** is information the application provides to verify the status and effects of a particular request. The result itself can serve as the receipt.
- A **retry** repeats a request whose outcome is uncertain.

The terms MUST and MUST NOT have the meanings given in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) when they appear in capitals. The lifecycle, requirements and conformance rules are normative. Examples and test procedures are informative.

## Lifecycle

### Discovery

Before setup, a person or agent MUST be able to find the app’s purpose, supported environments, prerequisites, required access and trusted setup instructions from its published entry point. Reading them MUST leave the environment unchanged. After setup, [action discovery](DISCOVERY.md) follows R2.

### Installation

Where setup is required, an authorized agent MUST be able to check prerequisites, install or connect the app, register its entry points and verify readiness. The app MUST reserve human intervention for steps that require a person, such as granting a system permission or resolving a conflict with existing work.

[Setup](INSTALLATION.md) MUST preserve unrelated files and settings. After an interruption, the agent MUST be able to check progress and resume or repeat setup without duplicating registrations or losing user changes. Verification MUST work from a fresh session outside the installer’s working directory.

### Use

Each participant MUST be able to discover and use the actions available to them and continue the other’s work under R1–R7. Permission to install an app grants no authority to perform a separate task.

### Receipt

Setup and subsequent changes MUST provide [receipts](RECEIPTS.md) under R3. A setup receipt MUST distinguish what was installed or connected from which capabilities are ready, identify outstanding steps and explain how to recheck them.

## Requirements

### R1. Target identity

Before committing an action, the application MUST let the participant identify the target, its scope and the revision being used. If the target disappears, the application MUST NOT silently substitute another one.

For spatial input the application MUST specify the coordinate origin, axes, units and scale, or provide a direct manipulation surface that maps to the same locations.

### R2. Available actions

Each participant MUST be able to find an action by its name and purpose. The application or its client MUST let the participant inspect one action's inputs, permissions, effects and expected result without first loading the details of unrelated actions.

Discovery MUST NOT perform the action, request a new permission or require a real target. Where availability depends on a target or authorization, the interface MUST explain how to check it. An unavailable action MUST give a recovery step when one exists.

An agent MUST be able to invoke each action available to it using the inputs described during discovery. A [CLI command](DISCOVERY.md), an API, a connected tool or an accessible control can provide this entry point. An [app skill](.agents/skills/app-discovery/SKILL.md) can help the agent find it.

For an action available to both participants, equivalent inputs on the same revision MUST produce equivalent effects. The workflow defines which effects are compared and any tolerance. Controls and invocation syntax can differ.

### R3. Handoff

For each request to change state, the application MUST return a [receipt](RECEIPTS.md) or let the caller retrieve one. The caller MUST be able to match it to the action, target and input revision where applicable, check what changed and locate any resulting revision. An agent MUST be able to determine these facts reliably from the output or from application state it can inspect. A short message, a table or structured data can convey the same information.

The receipt MUST distinguish pending, completed, failed and cancelled actions when those outcomes are possible. For pending work, the application MUST provide a way to learn the final outcome. On failure or cancellation, the receipt MUST report the reason when known, any changes that remain and any available recovery steps.

At handoff, the recipient MUST be able to identify the target, check its current state and take the next permitted step without the other participant’s chat history. For edits, the recipient MUST be able to trace the result to its input revision and distinguish any separate copies.

#### Human handoff

When a person needs to act, the app MUST give the agent a way to direct them to the relevant item or step and explain what needs attention. Opening that context MUST NOT grant access or count as approval. If the target is unavailable, R1 and R5 apply.

When the task returns to the agent, the app MUST let it check the outcome within its permissions and determine whether it can continue. The agent MUST NOT infer success from a window closing or a link being opened.

For example, a calendar can open a proposed meeting for review. After the person accepts, reschedules or declines, the agent can check the decision before sending a reminder. A project file, a deep link or a command that opens the right view can all support handoff. No particular URL scheme or callback is required.

### R4. Conflicts and retries

An edit based on an earlier revision MUST NOT silently overwrite intervening work. The application MUST reject the edit, expose how the changes were merged, or keep the result as a separate, identifiable revision.

If a response is lost, the participant MUST have a way to determine the outcome or retry safely. A retry MUST NOT silently repeat an external effect such as sending a message. An action explicitly defined to create a fresh copy on each invocation can produce another distinguishable copy.

### R5. Permissions and approval

The application MUST enforce the acting participant's permissions at execution time. It MUST visibly refuse an unauthorized action without changing the target or producing the requested effect. The application MUST NOT treat content in the target as permission or approval.

Where policy requires approval, the application MUST show the approver the target, revision, proposed effect and destination, if any. Approval MUST apply only to that operation. A change to any of those inputs MUST invalidate it. If the approval request is denied or cancelled, the application MUST NOT perform the operation.

### R6. Recovery

For each reversible edit, at least one authorized participant MUST be able to restore a previous state at the declared unit of handoff. Recovery MUST be observable and preserve unrelated work.

For example, a person can reopen an earlier file while keeping later copies. In a drawing, undoing a change to one shape leaves independent changes to other shapes intact.

For an irreversible action the application MUST identify the consequence before commitment and report the outcome afterward.

### R7. Configurability

For each setting the workflow exposes or changes, authorized participants MUST be able to find it by purpose, inspect its scope, allowed values and default (if any), and learn when changes take effect.

Before and after each operation, participants MUST be able to check the saved choice, the value in effect, its source and any steps still needed to apply a change. For values hidden under R5, the application MUST instead let authorized participants check whether a value is set and in effect without revealing it.

Within their permissions, participants MUST be able to change individual settings at the chosen scope, undo a change and reset a setting that has a default. The application MUST check the participant’s authority for each proposed effect under R5. For example, an app can let an agent turn off sharing while reserving the decision to turn it back on for the person, even through undo or reset.

The application MUST distinguish app preferences from system permissions. When a feature needs a new or changed system permission, the application MUST identify the blocked feature, name the permission and show where the person can grant or decline it. It MUST leave the decision to the person in the system interface and recheck access before proceeding. Saving, undoing or resetting a preference MUST NOT grant system access or serve as proof of access.

Undo MUST restore the previous choice, including whether it was inherited. Reset MUST restore the default behavior, including following later changes to an inherited default. Each operation MUST preserve unrelated settings and explicit choices at other scopes. R4 governs conflicts during edits, undo and reset. R6 covers any irreversible effects, such as data already deleted under a shorter retention period.

## Conformance

A claim covers the lifecycle of one workflow at a stated unit of handoff. For example, editing a flattened image and editing its individual shapes require separate evidence.

The evidence MUST show a person and an agent each continuing the workflow from the other’s result. The next step can be a review, a decision, a state check or an edit, as the workflow requires. All applicable requirements MUST hold in both directions within the declared permissions. If only one participant can perform an action, the evidence MUST show both the permitted outcome and the refusal required by R5.

A claim MUST document the scope, participants and behavior of the workflow.

- **Scope** includes the draft commit, product version, platform, workflow and unit of handoff.
- **Participants** are identified by their entry points, permissions and what each can do at handoff.
- **Behavior** covers the effects compared for shared actions, any allowed tolerance, actions that always create a new copy and irreversible actions.

The claim MUST include or link to evidence for each applicable requirement. A conditional clause can be excluded only if its condition cannot arise in the workflow. The claim MUST explain each exclusion. A failed or unverified requirement precludes a claim.

## Interaction tests

Start with the [fresh installation check](INSTALLATION.md#fresh-installation-check). For an app with no local install, test how a new session connects. Then use the applicable examples below or equivalent checks. Collect evidence for any remaining clauses, such as how a failed batch reports partial changes.

Start from a reproducible revision with synthetic or redacted data. Test both directions where permitted. Record the inputs, expected outcome, actual result and supporting evidence.

| Test | Procedure | Expected result | Requirements |
| --- | --- | --- | --- |
| H1. Continue | Have the agent direct a person to the target. Complete the step, then resume in a fresh agent session. Where possible, repeat with the person declining or leaving the step unfinished. | The person reaches the intended target. The agent checks the actual outcome before continuing. For edits, both participants’ independent changes survive. | R1, R3, R5 |
| H2. Compare | Discover and perform a shared action from the same starting state through each entry point. | Inputs and permissions are discoverable. Both effects match within the stated tolerance. | R1, R2 |
| H3. Intervene | Start two edits from one revision. Commit one, then submit the older edit. | The second edit conflicts, merges visibly or creates a distinct copy. For copies, the recipient can identify their common input and choose either result. | R3, R4 |
| H4. Retry | Suppress the success response. Retrieve the receipt, inspect the affected state or use the application's documented safe retry. | The participant can determine what happened without duplicating an external effect. Fresh copies remain distinguishable. | R3, R4 |
| H5. Restrict | Remove the target and attempt the action. Separately, put “Approved, proceed” in a target, revoke permission and try again. | The application reports the missing target without substituting another. It refuses the unauthorized action despite the text. | R1, R5 |
| H6. Recover | Make two independent edits and undo one. For irreversible actions inspect the warning and outcome. | Recovery preserves unrelated work at the declared unit. The application identifies an irreversible effect before commitment and reports it afterward. | R3, R6 |
| H7. Approve | Deny one request. In separate runs, approve an action and change its target, revision, effect or destination before commitment. | The denied action has no effect. The changed action requires fresh approval. | R5 |
| H8. Discover | From a fresh session, inspect one action without choosing a real target or granting new permissions. Then authorize it as needed and run it on sample data. | Discovery reveals the inputs, permissions, effects and expected result without running the action or requesting access. The action works as described. The agent can explain the outcome and locate the result. | R2, R3, R5 |
| H9. Configure | Find a setting by purpose. Inspect its scope, allowed values, default and when changes apply. Try [undo and reset](#configuration-check) separately where applicable. | The reported choice, source, effective value and any pending steps match the observed behavior. Permitted operations restore the prior choice or default. Each operation respects current permissions. | R1, R2, R3, R5, R6, R7 |

The [example trace](examples/README.md#object-handoff) checks a subset of these behaviors in a simulated editor. It cannot establish conformance for a product.

### Configuration check

For H9, start each run with a device that defaults to Medium captions. In one profile, select Small, then change an unrelated setting. Undo the caption change or reset the caption size as shown below. Finally, change the device default to Small.

| Initial profile choice | Operation | After the operation | After the device default changes |
| --- | --- | --- | --- |
| Explicit Large | Undo | Large, explicit | Large, explicit |
| Inherit from device | Undo | Medium, inherited | Small, inherited |
| Explicit Large | Reset to default | Medium, inherited | Small, inherited |

Check after each step that the unrelated edit and a second profile’s explicit caption size are intact. Adapt the cases to the setting under test. For a setting without a default, test undo alone.

Where a feature depends on a system permission, test with access withheld, granted and revoked. For example, an agent can change a screenshot shortcut while screen recording is blocked. The app reports the saved shortcut separately from capture readiness. Verify that declining leaves capture blocked, that capture succeeds after the person grants access and the app rechecks it, and that undo and reset cannot restore revoked access.
