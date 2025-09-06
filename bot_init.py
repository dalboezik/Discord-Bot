import disnake
from config import BOT_TOKEN
from disnake.ext import commands

intents = disnake.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


