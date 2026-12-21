# Skydive

> Skydive is an agent in the ChatGPT desktop app that watches your screen as live video and operates your apps by voice or text, including software with no integration or API.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🏪 Small business · 💻 Tech | Production-ready (new) | Included in ChatGPT Pro and Business Premium, within usage limits | 10 min |

## Why use it

Some work can't be automated the usual way: an old desktop accounting program, a supplier portal without an export button. Skydive uses them as a person would, while you watch and can take over.

- 🏪 **Small business:** *"Copy the totals from these five supplier PDFs into the open spreadsheet, one row each."*
- 💻 **Tech:** click through a desktop app's release checklist and describe anything that looks wrong.

For something that repeats on a schedule, a workflow tool such as [n8n](../../dev-workflows/n8n-v3/) or [Zapier](../../business-automation/zapier-agent-built-zaps/) is cheaper and more predictable.

## Requirements

- The ChatGPT desktop app on macOS 26 or later, or on Windows
- ChatGPT Pro (not available in the EEA, UK or Switzerland) or a Business Premium seat (wherever ChatGPT is available)

## Run it

1. Update the ChatGPT desktop app and select **Skydive** in the sidebar.
2. On a Mac, grant Screen Recording, then the permission that lets it click and type. The microphone is optional.
3. Close everything the task doesn't need: password managers, private chats, banking.
4. Give it one small task you can check at a glance, and watch it work.
5. To stop: press **Stop**, or **Esc** twice quickly on a Mac.

## How it works

Skydive receives a live video feed of the screen and controls its own pointer. It pauses for review before certain actions, such as sending a message or permanently deleting files. Moving the mouse or typing can pause it, but some actions may still finish, so use Stop when it matters. Usage counts against the same allowance as ChatGPT Work and Codex, and background listening counts too.

## ⚠️ Notes

- **It can see everything on screen and act as you.** Text in an email or web page could try to redirect it, so don't leave it alone with untrusted content.
- Don't use it for payments, payroll or deletions without checking each step.
- OpenAI says it doesn't keep or train on Skydive video or audio. It may keep a transcript, a text summary of the screen and a record of actions if a safety check flags something.
- After the plan allowance is used up, paid credits are charged by the second. Check the settings before long sessions.

## Links

- Announcement: <https://openai.com/index/meet-skydive/>
- Help and limits: <https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows>
