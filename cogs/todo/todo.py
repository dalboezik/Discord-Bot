import config
import disnake
import json
from disnake.ext import commands

class todo(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.slash_command(name="todo")
    async def todo(self, inter: disnake.CommandInteraction, argument: str, task: str = commands.Param(default=None)):

        if argument == "add":
            if not argument == None:
                if str(inter.author.id) in config.TODO__JSON:
                    with open("cogs/todo/todo.json", "w") as f:
                        config.TODO__JSON[str(inter.author.id)].append(task)
                        json.dump(config.TODO__JSON, f, indent=4)
                else:
                    with open("cogs/todo/todo.json", "w") as f:
                        config.TODO__JSON[str(inter.author.id)] = []
                        config.TODO__JSON[str(inter.author.id)].append(task)
                        json.dump(config.TODO__JSON, f, indent=4)  
                await inter.response.send_message(content=f"Die Aufgabe \"{task}\" wurde erfolgreich hinzugefügt.", ephemeral=True, delete_after=5) 
            else:
                inter.response.send_message(content="Gebe eine Aufgabe ein, die du hinzufügen möchtest.", ephemeral=True, delete_after=5)
        elif argument == "done":
            if not task == None:
                if task in config.TODO__JSON[str(inter.author.id)]:
                    config.TODO__JSON[str(inter.author.id)].remove(task)
                    await inter.response.send_message(content=f"Die Aufgabe \"{task}\" wurde erfolreich gelöscht.", ephemeral=True, delete_after=5)
                else:
                    await inter.response.send_message(content=f"Die Aufgabe \"{task}\" wurde nicht gefunden.", ephemeral=True, delete_after=5)
            else:
                await inter.response.send_message(content="Gebe eine Aufgabe ein, die du löschen möchtest.", ephemeral=True, delete_after=5)
        elif argument == "show":
            print(config.TODO__JSON[str(inter.author.id)])
            embed = disnake.Embed(title=f"{inter.author.global_name} TODO:")

            n = 1
            for task in config.TODO__JSON[str(inter.author.id)]:
                embed.add_field(name="", value=f"{n}. {task}", inline=False)
                n += 1

            await inter.response.send_message(embed=embed)
        elif argument == "help":
            await inter.response.send_message(content="``` add - eine Aufgabe hinzufügen \n done - eine Aufgabe löschen \n show - alle Aufgaben anzeigen```")
        else:
            await inter.response.send_message(content=f"Das Argument \"{argument}\" is falsch geschrieben oder existiert nicht. Benutze \"/todo help\" um hilfe zu bekommen.", ephemeral=True, delete_after=5)
    

def setup(bot: commands.Bot):
    bot.add_cog(todo(bot))