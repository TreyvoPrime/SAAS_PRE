import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
from pathlib import Path

# ----------------------------
# ENV LOAD
# ----------------------------
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

TOKEN = "MTQ4NzU5OTAzMjE3MDk3NTI5Mg.GgFmar.qTnqGGQkB6AeGAzTiR88C5qkLuOUfWF16jzLmg"
APP_ID = "1487599032170975292"

if not TOKEN:
    raise ValueError("DISCORD_TOKEN missing in .env")

# ----------------------------
# INTENTS
# ----------------------------
intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True
intents.moderation = True
intents.voice_states = True

# ----------------------------
# BOT SETUP
# ----------------------------
bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    application_id=int(APP_ID) if APP_ID else None
)

# ----------------------------
# LOAD MODULES
# ----------------------------
async def load_modules():
    modules_path = "./modules"
    premium_path = "./modules/premium"

    if not os.path.exists(modules_path):
        print("No modules folder found.")
        return

    # Load normal modules
    for filename in os.listdir(modules_path):
        full_path = os.path.join(modules_path, filename)

        if os.path.isfile(full_path) and filename.endswith(".py") and filename != "__init__.py":
            try:
                await bot.load_extension(f"modules.{filename[:-3]}")
                print(f"Loaded module: {filename}")
            except Exception as e:
                print(f"Failed to load {filename}: {e}")

    # Load premium modules
    if os.path.exists(premium_path):
        for filename in os.listdir(premium_path):
            full_path = os.path.join(premium_path, filename)

            if os.path.isfile(full_path) and filename.endswith(".py") and filename != "__init__.py":
                try:
                    await bot.load_extension(f"modules.premium.{filename[:-3]}")
                    print(f"Loaded premium module: {filename}")
                except Exception as e:
                    print(f"Failed to load premium module {filename}: {e}")
    else:
        print("No premium folder found.")

# ----------------------------
# SETUP HOOK
# ----------------------------
async def setup_hook():
    await load_modules()

    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands")
    except Exception as e:
        print("Sync failed:", e)

bot.setup_hook = setup_hook

# ----------------------------
# READY EVENT
# ----------------------------
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} ({bot.user.id})")
    print("Voice states intent:", bot.intents.voice_states)
    print("Moderation intent:", bot.intents.moderation)
    print("Members intent:", bot.intents.members)
    print("Message content intent:", bot.intents.message_content)

# ----------------------------
# RUN BOT
# ----------------------------
bot.run(TOKEN)