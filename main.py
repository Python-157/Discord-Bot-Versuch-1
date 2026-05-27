import os
import discord
from discord.ext import commands

# Token aus ENV (wichtig für Sicherheit!)
TOKEN = os.getenv("TOKEN")

# Intents (wichtig für neuere discord.py Version)
intents = discord.Intents.default()
intents.message_content = True

# Bot erstellen
bot = commands.Bot(command_prefix="!", intents=intents)

# ✅ Wenn Bot startet
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

# ✅ Ping Command
@bot.command()
async def ping(ctx):
    await ctx.send("🏓 pong")

# ✅ einfaches Hallo Command
@bot.command()
async def hello(ctx):
    await ctx.send(f"👋 Hallo {ctx.author.name}")

# ✅ Nachricht reagieren (optional)
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "hallo" in message.content.lower():
        await message.channel.send("👀 Ich habe 'hallo' gesehen!")

    # WICHTIG: Commands weiterlaufen lassen
    await bot.process_commands(message)

# Start
bot.run(TOKEN)
