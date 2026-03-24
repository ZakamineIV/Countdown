import discord
from discord.ext import tasks
from datetime import datetime
import os

TOKEN = os.getenv("DISCORD_TOKEN")

CHANNEL_ID = 123456789012345678  # remplace par ton salon
TARGET_DATE = datetime(2026, 6, 1)

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Connecté : {client.user}")
    countdown.start()

@tasks.loop(hours=24)
async def countdown():
    channel = client.get_channel(CHANNEL_ID)
    now = datetime.now()
    days = (TARGET_DATE - now).days

    if days > 0:
        await channel.send(f"⏳ Il reste {days} jours avant l'événement !")
    else:
        await channel.send("🎉 C'est aujourd'hui !")
        countdown.stop()

client.run(TOKEN)