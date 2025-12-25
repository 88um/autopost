from utils import *
from configs import * 
from models.customer import Customer
from datetime import timedelta, datetime
from discord.ext.commands import MemberConverter, UserConverter
from decorators import authed
converter = MemberConverter()
convert = UserConverter()

@bot.command(name = 'auth')
@commands.has_permissions(administrator=True)
async def auth(ctx : commands.Context, usr : discord.User, months : float = None):
    """
    Description
    ---------
    Authorizes a 
    
    Discord User

    Parameters
    ----------
    member : discord.User
        The unique member to authorize
    months : int
        Timeframe in months before authorization expires

    """
    member= await converter.convert(ctx=ctx, argument=str(usr))
    id = str(member.id)
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    if not months:
        await ctx.reply(content="How many months to auth? (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);months = msg.content
        if months == 'stop' or months== 'Stop':await ctx.send('Command Received. Stopping Process.');return
    months = float(months)
    now = datetime.now()
    days = now + timedelta(days=(30*months))

    if await root.get_customer(id):
       return  await ctx.reply(f"{member.name} is already authorized!") 

    await root.add_customer(Customer(user_id=id,channel_id=str(ctx.channel.id),name=member.display_name, expire_at=days))
    await ctx.reply(f"{member.display_name} has been authorized for {(months)} months!")
    




@bot.command(name = 'unauth')
@commands.has_permissions(administrator=True)
async def unauth(ctx : commands.Context, usr : discord.User):
    """
    Description
    ---------
    De-Authorizes a 
    
    Discord User

    Parameters
    ----------
    member : discord.User
        The unique member to authorize

    """
    member= await converter.convert(ctx, str(usr))
    id = str(member.id)
    if not await root.get_customer(id):
        await ctx.reply(f"{member.display_name} is not authorized.")
    else:
        await root.delete_customer(id)
        await ctx.reply(f"{member.display_name} has been de-authed!")





@bot.command(name = 'state')
@commands.has_permissions(administrator=True)
async def state_clear(ctx : commands.Context, usr: str):
    acc = running.get(usr) or await root.get_account(usr.lower())
    acc.state.clear()
    await ctx.send("cleared!")


@bot.command(name = 'renew')
@commands.has_permissions(administrator=True)
async def auth(ctx : commands.Context, usr : discord.User, months : float = None):
    """
    Description
    ---------
    Authorizes a 
    
    Discord User

    Parameters
    ----------
    member : discord.User
        The unique member to authorize
    months : int
        Timeframe in months before authorization expires

    """
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    member= await converter.convert(ctx=ctx, argument=str(usr))
    id = str(member.id)
    if months == None:
        await ctx.reply(content="How many months to auth? (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);months = msg.content
        if months == 'stop' or months== 'Stop':await ctx.send('Command Received. Stopping Process.');return
    months = float(months)
    now = datetime.now()
    days = now + timedelta(days=(30*months))
    customer = await root.get_customer(id)
    if not customer:
        return await ctx.reply(f"{member.display_name} is not already authorized")

    customer.expire_at = days
    await root.update_customer(customer)
    return await ctx.reply(f"{member.display_name} has been renewed for {months} month(s)!")

    

@bot.command(name = 'sub')
@authed
async def sub(ctx : commands.Context, usr = None):
    """
    Description
    ---------
    Checks sunb

    """
    if usr and ctx.author.guild_permissions.administrator:
        member= await converter.convert(ctx=ctx, argument=str(usr))
        customer = await root.get_customer(member.id)
        if not customer:return await ctx.send("User is not authed!")
        date_string = customer.expire_at.strftime("%B %d, %Y at %I:%M %p UTC")
        today = datetime.today()
        delta = customer.expire_at - today
        days_ahead = delta.days
        await ctx.reply(f"{member.display_name}'s subscription ends on: **{date_string}**\n---------\nThat is **{days_ahead} days ahead.**")
    else:
        member = ctx.author
        customer = await root.get_customer(member.id)
        date_string = customer.expire_at.strftime("%B %d, %Y at %I:%M %p UTC")
        today = datetime.today()
        delta = customer.expire_at - today
        days_ahead = delta.days
        await ctx.reply(f"Your subscription ends on: **{date_string}**\n---------\nThat is **{days_ahead} days ahead.**")

    

