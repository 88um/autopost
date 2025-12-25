from configs import *
from utils import *
from client import Client




def authed(func):
    """
    Description
    ---------
    Check if a discord member 
    
    Is authorized to use

    This bot
    
    """
    
    async def wrapper(ctx : commands.Context,*args, **kwargs):
        if ctx.channel.id == 914142241642143744:return 
        cursor = str(ctx.author.id)
        customer = await root.get_customer(cursor)
        if not customer:
            return await ctx.reply("You are not authorized to use this bot! Contact an admin to purchase.")
        elif customer.is_expired():
            return await ctx.reply("Your subscription has expired! Please contact an admin to renew.")
        else:
            customer.channel_id = str(ctx.channel.id)
            await root.update_customer(customer)
            return await func(ctx,*args, **kwargs)
    return wrapper




def is_running(func):
    """
    Description
    ---------
    Checks if a username
    
    Is already running

    
    """
    async def wrapper(ctx : commands.Context, username: str, *args, **kwargs):
        if running.get(username.lower()):
                 return await ctx.reply(f"This account is already logged in! Use **!start {username}** ")
        else:
            return await func(ctx,username,*args, **kwargs)
    return wrapper




def is_collecting(func):
    """
    Description
    ---------
    Checks if a username
    
    Is already running

    
    """
    async def wrapper(ctx : commands.Context, username: str, *args, **kwargs):
        acc : Client = running.get(username.lower()) or await root.get_account(username)
        if acc.is_collecting:
            return await ctx.reply(f"This account is currently collecting posts. Please be patient until the process has finished.")
        return await func(ctx,username,*args, **kwargs)
    return wrapper



def is_posting(func):
    """
    Description
    ---------
    Checks if a username
    
    Is already running

    
    """
    async def wrapper(ctx : commands.Context, username: str, *args, **kwargs):
        acc : Client = running.get(username.lower()) or await root.get_account(username)
        if acc.is_posting:
            return await ctx.reply(f"This account is already posting!")
        return await func(ctx,username,*args, **kwargs)
    return wrapper



def is_deleting(func):
    """
    Description
    ---------
    Checks if a username
    
    Is already running

    
    """
    async def wrapper(ctx : commands.Context, username: str, *args, **kwargs):
        acc : Client = running.get(username.lower()) or await root.get_account(username)
        if acc.is_deleting:
            return await ctx.reply(f"This account is currently deleting posts. Please be patient until the process has finished.")
        return await func(ctx,username,*args, **kwargs)
    return wrapper



def loggedin(func):
    """
    Description
    ---------
    Checks if a username
    
    Is already running

    
    """
    async def wrapper(ctx : commands.Context, username: str, *args, **kwargs):
        acc = await root.get_account(username)
        if (acc and acc.owner == str(ctx.author.id)) or username.lower() == "all":
            return await func(ctx,username,*args, **kwargs)
        else:
            return await ctx.reply("No such account found!")
    return wrapper





