import disnake
from bot_init import bot
from disnake.ext import commands

class clear(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.slash_command(name="clear", description="Die History des channels löschen")
    async def clear(self, inter: disnake.CommandInteraction):

        await inter.response.defer(ephemeral=True)

        async for message in inter.channel.history():
            await message.delete()

        await inter.followup.send("Die History wurde erfolreich gelöscht", ephemeral=True, delete_after=5)

def setup(bot: commands.Bot):
    bot.add_cog(clear(bot))