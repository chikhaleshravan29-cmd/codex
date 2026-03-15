import os
from pathlib import Path

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
COMMAND_PREFIX = os.getenv("COMMAND_PREFIX", "!")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)


@bot.event
async def on_ready() -> None:
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("------")


async def _build_attachments(paths: list[str]) -> list[discord.File]:
    files: list[discord.File] = []
    for raw_path in paths:
        path = Path(raw_path).expanduser().resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Attachment not found: {path}")
        files.append(discord.File(path))
    return files


@bot.command(name="senddm")
@commands.has_permissions(administrator=True)
async def send_custom_dm(
    ctx: commands.Context,
    user: discord.User,
    *,
    payload: str,
) -> None:
    """
    Send a custom DM to a user.

    Usage:
      !senddm @user Your custom message
      !senddm @user Message text | file1.txt file2.png

    Separate attachment paths from the message with a single `|`.
    """
    message_text, _, attachment_block = payload.partition("|")
    message_text = message_text.strip()
    attachment_paths = [item.strip() for item in attachment_block.split() if item.strip()]

    if not message_text:
        await ctx.reply("Please provide a DM message.")
        return

    try:
        attachments = await _build_attachments(attachment_paths)
    except FileNotFoundError as exc:
        await ctx.reply(str(exc))
        return
    except Exception as exc:  # pragma: no cover - defensive handling for runtime API errors
        await ctx.reply(f"Could not prepare attachments: {exc}")
        return

    try:
        await user.send(content=message_text, files=attachments)
        await ctx.reply(f"✅ DM sent to {user.mention}")
    except discord.Forbidden:
        await ctx.reply("❌ I cannot DM that user (DMs might be closed).")
    except discord.HTTPException as exc:
        await ctx.reply(f"❌ Failed to send DM: {exc}")


@send_custom_dm.error
async def send_custom_dm_error(ctx: commands.Context, error: commands.CommandError) -> None:
    if isinstance(error, commands.MissingPermissions):
        await ctx.reply("❌ You need administrator permissions to use this command.")
    elif isinstance(error, commands.BadArgument):
        await ctx.reply("❌ Could not parse the user. Example: !senddm @user Hello")
    else:
        await ctx.reply(f"❌ Unexpected error: {error}")


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("Missing DISCORD_BOT_TOKEN in environment variables.")

    bot.run(TOKEN)
