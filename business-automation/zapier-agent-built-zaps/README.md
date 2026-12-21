# Zapier agent-built Zaps

> Describe a repetitive job to Claude, ChatGPT or another assistant, and it builds a Zap that Zapier then runs on a trigger or schedule, without the chat staying open.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🏪 Small business | Beta | Freemium (runs use Zapier tasks) | 10 min |

## Why use it

Asking an assistant to "check for new leads" every hour is slow and uses up your plan. A Zap does it only when something happens. Here the assistant does the building, so you get a dependable workflow without learning the editor.

Use case (🏪): a new enquiry arrives through the website form → the contact is created in the CRM → the owner gets a message with the details. Set up in one conversation.

## Requirements

- A Zapier account (free or paid). You can sign up or log in with a Claude account.
- An assistant that can connect to Zapier, such as Claude, ChatGPT or Cursor
- Logins for the apps you want to link

## Run it

1. Connect Zapier to your assistant from <https://zapier.com/mcp>. In Claude, find Zapier in the connector directory and choose **Connect**.
2. Allow only the apps and actions this job needs.
3. Describe the job, starting with "Create a Zap":

   ```text
   Create a Zap: when a new response arrives in my "Website enquiry" Google Form,
   create or update the contact in HubSpot, then send me a Slack message with the
   name, email and question. Don't email the customer.
   ```

4. Open the Zap in Zapier, read each step and send one test entry through it.
5. Turn it on. Check the run history after a few days.

## How it works

The assistant writes the workflow through Zapier's connection and deploys it to your account. Most steps run as ordinary automation; AI is used only in steps that need judgement. If a Zap breaks, Zapier can prepare a fix, and it asks before high-risk or low-confidence changes. Workflows can also pause for a person's approval.

## ⚠️ Notes

- Beta: features and pricing can change. Check how many tasks a workflow uses before you scale it up.
- The assistant never sees your app passwords, but it can use every action you allow. Leave out "delete" and "send" unless they're needed.
- Add an approval step before anything that emails customers, moves money or changes prices.

## Links

- Agent-built Zaps: <https://zapier.com/blog/agent-built-zaps/>
- Sign in with Claude: <https://zapier.com/blog/sign-in-to-zapier-with-claude/>
- Zapier MCP: <https://zapier.com/mcp>
