from configs import *
from utils import *
from configs import *
from commands.admin import *
from commands.runt import *
from commands.settings import *
from commands.manual import *
from commands.start import *


@bot.event


async def on_ready():
    print("> Ready")
    try:asyncio.ensure_future(restore())
    except:pass


async def on_command_error(ctx, error): 
    if isinstance(error, commands.CommandNotFound): 
        return



bot.run(TOKEN)