# Discord DM Bot

A Discord bot that sends custom direct messages (DMs) to a selected user, with optional file attachments.

## What this bot does
- Sends a DM to a mentioned user from a server command.
- Allows optional attachments in the same command.
- Restricts command usage to server admins.

## Requirements
- Python 3.10+
- A Discord account
- A Discord application + bot token

## 1) Create your Discord bot (Developer Portal)
1. Open: https://discord.com/developers/applications
2. Click **New Application**.
3. Open **Bot** tab → **Add Bot**.
4. Copy/reset your bot token.
5. In **Privileged Gateway Intents**, enable:
   - **MESSAGE CONTENT INTENT**
   - **SERVER MEMBERS INTENT**

## 2) Invite the bot to your server
1. Go to **OAuth2 → URL Generator**.
2. Under **Scopes**, check `bot`.
3. Under **Bot Permissions**, check at least:
   - `View Channels`
   - `Send Messages`
   - `Read Message History`
4. Open the generated URL and invite the bot.

> Your own Discord account must have Administrator permission in that server to run `!senddm`.

---

## Run without VPS (recommended options)

You do **not** need a VPS. Use one of these:

### Option A: Run on your own PC/Laptop (no hosting cost)
Use this if your computer can stay on while the bot is needed.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set your `.env`:

```env
DISCORD_BOT_TOKEN=your_real_bot_token
COMMAND_PREFIX=!
```

Start:

```bash
python bot.py
```

If terminal shows `Logged in as ...`, the bot is online.

### Option B: Free cloud app platforms (no VPS management)
You can deploy this as a **worker** process on platforms like **Railway** or **Render**.

This repo includes a `Procfile`:

```text
worker: python bot.py
```

#### Railway quick steps
1. Push this repo to GitHub.
2. Create a Railway project from that repo.
3. Add environment variables:
   - `DISCORD_BOT_TOKEN`
   - `COMMAND_PREFIX` (optional, default `!`)
4. Deploy.

#### Render quick steps
1. Push this repo to GitHub.
2. Create a **Background Worker** service from repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `python bot.py`
5. Add env vars:
   - `DISCORD_BOT_TOKEN`
   - `COMMAND_PREFIX`

---

## Use the command in your server
### Send DM only
```text
!senddm @user Hello! This is a custom DM.
```

### Send DM with attachments
```text
!senddm @user Here are your files | ./docs/info.pdf ./images/pic.png
```

Rules:
- Text before `|` = DM text.
- Text after `|` = file paths (space-separated).
- Attachment files must exist on the machine/platform where bot runs.

## Important note about attachments on cloud hosts
If you deploy on Railway/Render, attachment paths must point to files that exist inside that runtime/container. Local files from your computer will not be available there unless included in repo or downloaded by your bot logic.

## Troubleshooting
- **Bot online but command not working**
  - Enable `MESSAGE CONTENT INTENT` in Developer Portal.
  - Ensure bot can read/send messages in that channel.
- **Cannot DM user**
  - User may block DMs from server members.
- **Attachment not found**
  - Path is invalid on the host machine.
- **Missing token error**
  - `.env` missing or `DISCORD_BOT_TOKEN` empty.
