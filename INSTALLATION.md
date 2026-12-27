# Installation

Give an agent the app’s public link and a request to install it. The agent should be able to finish setup, check the result and explain any remaining step. For a hosted app, setup may be as simple as connecting an account.

## Publish a starting point

Link to a short procedure the agent can read before installing anything. Include supported platforms, prerequisites, required permissions, what will change and a way to verify the installation. A package page, repository or installation skill can serve this purpose.

## Keep the agent in charge of routine steps

1. **Check first.** Detect an existing installation and compatible tools. Reuse working components. Report conflicts before replacing anything.
2. **Set up.** Install from the trusted source and register the app, commands and skills needed by the selected clients. Make the procedure safe to run again.
3. **Pause only where necessary.** Open the relevant system panel when a person must grant access. Name the blocked feature. Respect a refusal and finish the steps that remain available.
4. **Verify.** Check the actual entry points from a fresh session. Use a harmless fixture for a functional check. Return a [receipt](RECEIPTS.md) with the installed version, usable actions and any outstanding step.

For example, a calendar might report “Installed. Local drafts are ready. Connecting your work calendar requires sign-in.” After sign-in, the agent checks the connection and continues without reinstalling the app.

## Fresh installation check

| Start with | Expected behavior |
| --- | --- |
| A clean session and the published link | The agent finds prerequisites and setup instructions without relying on a previously installed skill. |
| A required permission withheld | Setup identifies the blocked action and leaves independent features usable. |
| A completed or interrupted installation | Repeating setup preserves settings and produces one working registration per entry point. |
| An unrelated file at a destination | Setup preserves the file and reports the conflict. |
| A new session outside the checkout | The client finds the installed app and its actions. A check on sample data verifies the result. |

Record which steps required the person and why. An existing permission grant tests reuse of that grant. Test the first grant separately.
