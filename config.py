import os
import json
from dotenv import load_dotenv


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
NEW_MEMBERS_CHANNEL_ID = int(os.getenv("NEW_MEMBERS_CHANNEL_ID"))

with open("cogs/todo/todo.json", "r") as TODO__JSON:
    TODO__JSON = json.load(TODO__JSON)