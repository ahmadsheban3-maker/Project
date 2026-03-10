import discord
from discord.ext import commands
from discord import app_commands
import json
import subprocess
import os
from dotenv import load_dotenv
from mcstatus import JavaServer

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
CHAT_CHANNEL = int(os.getenv("CHAT_CHANNEL_ID"))

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

with open("servers.json") as f:
    data = json.load(f)

servers = data["servers"]

java_process = None
bedrock_process = None


class ServerDropdown(discord.ui.Select):
    def __init__(self):

        options = []

        for s in servers:
            options.append(
                discord.SelectOption(
                    label=s["name"],
                    description=f'{s["ip"]}:{s["port"]}',
                    value=s["name"]
                )
            )

        super().__init__(
            placeholder="Select a Minecraft server",
            options=options
        )

    async def callback(self, interaction: discord.Interaction):

        global java_process
        global bedrock_process

        server = next(s for s in servers if s["name"] == self.values[0])

        if server["type"] == "java":

            java_process = subprocess.Popen([
                "node",
                "java_bot.js",
                server["ip"],
                str(server["port"]),
                str(CHAT_CHANNEL)
            ])

        else:

            bedrock_process = subprocess.Popen([
                "node",
                "bedrock_bot.js",
                server["ip"],
                str(server["port"]),
                str(CHAT_CHANNEL)
            ])

        await interaction.response.send_message(
            f"✅ Joining **{server['name']}**"
        )


class ServerView(discord.ui.View):
    def __init__(self):
        super().__init__()
        self.add_item(ServerDropdown())


@bot.tree.command(name="servers", description="Open Minecraft server menu")
async def servers_menu(interaction: discord.Interaction):

    await interaction.response.send_message(
        "Select a server:",
        view=ServerView()
    )


@bot.tree.command(name="status", description="Check server status")
@app_commands.describe(ip="Server IP", port="Port")
async def status(interaction: discord.Interaction, ip: str, port: int):

    try:

        server = JavaServer.lookup(f"{ip}:{port}")
        status = server.status()

        await interaction.response.send_message(
            f"🟢 Online\nPlayers: {status.players.online}/{status.players.max}"
        )

    except:

        await interaction.response.send_message("🔴 Server offline")


@bot.event
async def on_message(message):

    if message.channel.id != CHAT_CHANNEL:
        return

    if message.author.bot:
        return

    try:

        with open("mc_chat.txt", "w") as f:
            f.write(message.content)

    except:
        pass

bot.run(TOKEN)