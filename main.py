import disnake
from bot_init import bot
from config import BOT_TOKEN

@bot.event
async def on_ready():
    print(f"{bot.user} is live")

bot.load_extension("cogs.ping")
bot.load_extension("cogs.clear")
bot.load_extension("cogs.userinfo")
bot.load_extension("cogs.membersGreeting")
bot.load_extension("cogs.remind")
bot.load_extension("cogs.todo.todo")


if __name__ == "__main__":
    bot.run(BOT_TOKEN)