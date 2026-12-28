# Antigravity remote agents and mobile app

> Google Antigravity can run coding agents in Google-managed cloud environments, and its Android and iOS app lets you follow them, answer their questions and approve their actions from your phone.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 💻 Tech · 🏪 Small business | Beta | Free tier available (free and Plus limited to the Helium and Hydrogen models) | 10 min |

## Why use it

A local agent stops when the laptop closes. Remote agents keep going in an isolated cloud environment connected to your GitHub repository, and the phone app tells you only when an agent is blocked or finished – so a long refactor, a dependency upgrade or a flaky-test hunt can run while you're away.

Use case (💻): before leaving, a developer starts "upgrade the test suite to the new framework version and open a PR"; on the train they approve one terminal command and review the diff. Use case (🏪): a one-person shop with a small website asks for a content update and approves it from the phone.

## Requirements

- A personal Google account, or an eligible Workspace account (Gemini Team plans or Workspace pay-as-you-go; Gemini Enterprise accounts aren't eligible)
- A GitHub repository for remote projects
- The latest Antigravity app on Mac, Windows or Linux, and the mobile app from Google Play or the App Store (Workspace sign-in on iOS was still pending at launch)

## Run it

1. Update Antigravity on your computer from <https://antigravity.google/download/>.
2. Create a remote project and connect it to one GitHub repository.
3. Install the mobile app and sign in with the same account. It pairs with the desktop app or CLI over an encrypted connection.
4. Start a task with a clear finish line, for example:

   ```text
   Fix the failing tests in tests/billing/, keep changes inside src/billing/,
   and open a draft pull request. Ask before installing new packages.
   ```

5. Approve or deny commands from the notification, then review the pull request as usual.

## How it works

Each remote agent runs in its own Google-managed environment. The mobile app shows a dashboard of agents that need input, are running or have finished; you can send follow-ups mid-task and approve or deny terminal commands. A plugin marketplace connects agents to Gmail, Docs, Sheets, Slides and more.

## ⚠️ Notes

- Give the remote project access to one repository, and require pull requests and reviews on its default branch.
- Approving a command from a lock-screen notification is easy to do without reading it. Read the full command first.
- Free and Plus tiers run only the lighter models; heavier tasks may need a paid plan.

## Links

- Download and docs: <https://antigravity.google/download/>
- Teams and Workspace: <https://antigravity.google/docs/teams/> · <https://antigravity.google/docs/workspace/>
- Launch coverage: <https://9to5google.com/2026/12/21/google-antigravity-android-iphone/>
