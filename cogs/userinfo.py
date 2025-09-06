import disnake 
from disnake.ext import commands

class userinfo(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.slash_command(name="userinfo", description="Zeigt Informationen über einen User an")
    async def userinfo(self, inter: disnake.CommandInteraction, member: disnake.Member):
        embed = disnake.Embed(
            title=f"👤 Informationen zu dem user {member}"
        )

        embed.add_field(name="", value=f"🆔 **ID:** {member.id}", inline=False)
        embed.add_field(name="", value=f"📅 **Account erstellt:** {member.created_at.date()}", inline=False)
        embed.add_field(name="", value=f"📅 **Server beigetreten:** {member.joined_at.date()}", inline=False)
        embed.add_field(name="", value=f"✅ **Status:** {member.status}", inline=False)

        await inter.response.send_message(
            embed=embed,
            ephemeral=True
        )

def setup(bot: commands.Bot):
    bot.add_cog(userinfo(bot))