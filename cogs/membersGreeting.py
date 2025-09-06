import disnake
from config import NEW_MEMBERS_CHANNEL_ID
from disnake.ext import commands

class membersGreeting(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener(name="on_member_join")
    async def on_member_join(self, member: disnake.Member):
        embed = disnake.Embed(
            title=f"Willkommen {member.global_name}",
            description="> Fühl dich wie zu Hause."
        )

        embed.set_thumbnail(url=member.display_avatar)

        await member.guild.get_channel(NEW_MEMBERS_CHANNEL_ID).send(embed=embed)


def setup(bot: commands.Bot):
    bot.add_cog(membersGreeting(bot))