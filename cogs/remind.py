import asyncio
import disnake
from disnake.ext import commands



class remind(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot


    def parse_time(self, time: str) -> int:
        unit = time[-1]
        value = int(time[:-1])

        if unit == "s":
            return value
        elif unit == "m":
            return value * 60
        elif unit == "h":
            return value * 3600
        else:
            raise ValueError
            

    @commands.slash_command(name="remind")
    async def remind(self, inter: disnake.CommandInteraction, time: str, message: str):
        
        try:
            seconds = self.parse_time(time)
        except ValueError:
            await inter.response.send_message(content="❌ Ungültige Zeit! Bitte benutze z. B. `10s`, `5m`, `2h`.", ephemeral=True)
        
        await inter.response.send_message(content=f"⏰ Erinnerung in {time}: **{message}**")

        await asyncio.sleep(seconds)

        await inter.channel.send(content=f"🔔 Hey {inter.author.mention}, vergiss nicht: **{message}**")

def setup(bot: commands.Bot):
    bot.add_cog(remind(bot))