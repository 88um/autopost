import discord
import os
import cloudinary
import traceback
from dotenv import load_dotenv
from discord.ext import commands 
from cloudinary.uploader import upload, destroy
intents = discord.Intents.default()
intents.members = True



load_dotenv()
api_secret = os.getenv("API_SECRET")
api_key = os.getenv("API_KEY")
cloud_name = os.getenv("CLOUD_NAME")
TOKEN =  os.getenv("BOT_TOKEN")
ADMIN_CHANNEL = 959673678642167848
cloudinary.config(
    cloud_name=cloud_name,
    api_key=api_key,
    api_secret=api_secret
)



bot = commands.Bot(command_prefix=",", intents=intents)
bot.remove_command("help")

