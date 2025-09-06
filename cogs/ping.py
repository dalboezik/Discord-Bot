import disnake
from bot_init import bot
from disnake.ext import commands

class ping(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.slash_command(name="ping")
    async def ping(slef, inter: disnake.CommandInteraction):
        await inter.response.send_message(content=f"pong ({bot.latency * 1000:.2f} ms)")

def setup(bot: commands.Bot):
    bot.add_cog(ping(bot))

