import discord
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.presences = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    await client.change_presence(
        status=discord.Status.online,
        activity=discord.Game("Online 24/7")
    )

client.run(TOKEN)