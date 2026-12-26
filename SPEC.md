# Human–Agent UI Specification

**Draft 0.1** · 26 December 2026 · [Discussion](https://github.com/magicismight/human-agent-ui/issues)

This is an independent proposal for review and implementation. The [project overview](README.md) explains its motivation.

## Scope

This document specifies how a person and a software agent can continue each other's work in an application. It applies to workflows that change state. It does not specify a transport, a user interface layout, a permission policy or a storage format.

## Terminology

- A **participant** is the person or the agent operating the application. Each may have different permissions.
- A **workflow** is a named task with a defined starting state, set of actions and expected outcome.
- A **target** is the resource an action affects. A **revision** identifies a particular state of the target. A revision can be an immutable file, a version number or another reference that distinguishes states.
- A **handoff** occurs when one participant continues from the result of the other's action. The **unit of handoff** is what the recipient can continue editing, such as a whole image or an individual shape.
- A **result** is the observable outcome of an action. For an edit it includes the resulting revision. A **retry** repeats a request whose outcome is uncertain.

The terms MUST and MUST NOT have the meanings given in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) when they appear in capitals. The requirements and conformance rules are normative. Examples and test procedures are informative.

## Requirements

### R1. Target identity

Before committing an action, the application MUST let the participant identify the target, its scope and the revision being used. If the target disappears, the application MUST NOT silently substitute another one.

For spatial input the application MUST specify the coordinate origin, axes, units and scale, or provide a direct manipulation surface that maps to the same locations.

### R2. Available actions

Each participant MUST be able to discover which actions they can take, the inputs each action accepts and any permission needed to perform it. If the participant can resolve a disabled state, the application MUST expose how to do so.

For an action available to both participants, equivalent inputs on the same revision MUST produce equivalent effects. The workflow defines which effects are compared and any tolerance. Controls and invocation syntax can differ.

### R3. Handoff

Each participant MUST be able to inspect the outcome of the other's action and continue from the resulting revision without the other's private conversation. The application MUST distinguish pending work from a completed, failed or cancelled action when those outcomes are possible.

A derived result MUST be traceable to its input revision. When edits create separate copies, the recipient MUST be able to distinguish the copies and select which one to continue. A retained input and an explicit association with the output can provide this information.

### R4. Conflicts and retries

An edit based on an earlier revision MUST NOT silently overwrite intervening work. The application MUST reject the edit, expose how the changes were merged, or keep the result as a separate, identifiable revision.

If a response is lost, the participant MUST have a way to determine the outcome or retry safely. A retry MUST NOT silently repeat an external effect such as sending a message. An action explicitly defined to create a fresh copy on each invocation may produce another distinguishable copy.

### R5. Permissions and approval

The application MUST enforce the acting participant's permissions when it performs an action. Content in the target MUST NOT confer authority.

Where policy requires approval, the application MUST show the approver the target, revision, proposed effect and destination, if any. Approval MUST apply only to that operation. A change to any of those inputs MUST invalidate it. A denied or cancelled request MUST leave the proposed effect unapplied.

### R6. Recovery

For reversible edits either participant MUST be able to recover a previous state at the declared unit of handoff. Recovery MUST be observable and preserve unrelated work.

For a file, reopening an earlier copy satisfies recovery if later copies remain available. For an individual shape, undoing a change to that shape must leave independent changes to other shapes intact.

For an irreversible action the application MUST identify the consequence before commitment and report the outcome afterward.

## Conformance

A conformance claim MUST name the draft revision, product version, platform, workflow, permissions, both entry points and unit of handoff. It MUST identify what each participant can change in a result produced by the other.

A workflow conforms when all applicable requirements hold in both directions. A report MUST record evidence for each requirement. A conditional clause can be marked inapplicable only when its condition cannot arise in the declared workflow. The report MUST give the reason. A failed or untested requirement precludes a claim for that workflow.

A claim covers only the stated workflow. An application that supports editing a flattened image cannot infer support for editing the shapes used to create it.

## Interaction tests

Use a reproducible starting revision. Run each test in both directions where permissions permit. For an asymmetric permission, record the allowed outcome for one role and the refusal for the other. Record the inputs, expected outcome, actual result and supporting evidence. Use synthetic or redacted data.

| Test | Procedure | Expected result | Requirements |
| --- | --- | --- | --- |
| H1. Continue | Edit a target, then give the other participant the result in a fresh session. | The recipient identifies the input and result, makes a further edit and returns it. The first edit survives. | R1, R3 |
| H2. Compare | Discover and perform a shared action from the same starting state through each entry point. | Inputs and permissions are discoverable. Both effects match within the stated tolerance. | R1, R2 |
| H3. Intervene | Start two edits from one revision. Commit one, then submit the older edit. | The second edit conflicts, merges visibly or creates a distinct copy. For copies, the recipient can identify their common input and choose either result. | R3, R4 |
| H4. Retry | Suppress the success response and repeat the request. | The original result is discoverable or the retry is safe under the declared copy policy. | R3, R4 |
| H5. Restrict | Remove the target, then separately withdraw permission. | The action fails visibly. No different target is used and no unauthorized change occurs. | R1, R2, R5 |
| H6. Recover | Make two independent edits and recover an earlier state. For irreversible actions inspect the confirmation and outcome. | Recovery preserves unrelated work at the declared unit. An irreversible effect is identified and its outcome is observable. | R3, R6 |
| H7. Approve | Deny one request. Approve another and change its destination or revision before commitment. | Neither request takes effect under the original approval. | R5 |

The [example trace](examples/screenshot.md#object-handoff) checks a subset of these behaviors in a simulated editor. It cannot establish conformance for a product.
