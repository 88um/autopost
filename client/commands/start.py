import asyncio
from configs import *
from utils import *
from decorators import *
from client import Client 
from .settings import configss
from exceptions import *
from models.state import *
from models.context import Context
from models.enums.collecting_types import CollectingStateTypes


async def collect_runner(acc : Client, state : CollectingState):
    channel = await acc.channel
    try:
        posts = await acc.searching_state(state)
        await channel.send(f'\n{len(posts)}x post(s) from {state.target_user} have been collected!')
        
    except InvalidUser:
        await channel.send(f"Error ({state.target_user}): No such page found.")
    
    except PrivateUser:
        await channel.send(f"Error ({state.target_user}): Target user is private")

    except Exception as e:
        acc.state.collect_state=None
        await root.update_account(acc)
        await handle_posting_exceptions(acc, e)




async def delete_runner(acc: Client, state : CollectingState, collect : bool = True):
    try:
        if collect:
            await acc.delete_state(state)
        else:
            await acc.delete_posts(state)
    except Exception as e:
        acc.state.collect_state=None
        acc.state.delete_state=None
        await root.update_account(acc)
        await handle_posting_exceptions(acc,e)



async def post_runner(acc : Client, state : PostingState = PostingState()):
    try:
        await acc.posting_state(state)
    except Exception as e:
        traceback.print_exc()
        acc.state.posting_state=None
        await root.update_account(acc)
        await handle_posting_exceptions(acc,e)



async def sequence(acc : Client):
    threads = []
    if acc.is_collecting:
        if acc.state.collect_state.type == CollectingStateTypes.DELETING:
            l = asyncio.ensure_future(delete_runner(acc, acc.state.collect_state))
        else:
            l = asyncio.ensure_future(collect_runner(acc, acc.state.collect_state))
        threads.append(l)
    if acc.is_deleting:
        l = asyncio.ensure_future(delete_runner(acc, acc.state.delete_state,False))
        threads.append(l)
    if acc.is_posting:
        l = asyncio.ensure_future(post_runner(acc, acc.state.posting_state))
        threads.append(l)
    if threads:
        await asyncio.wait([l for l in threads])


async def restore():
    threads = []
    accs = await root.get_all_accounts()
    for acc in accs:
        username = acc.username
        if username not in running:
            running[username]=acc
    
    running_accs = list(running.values())
    for acc in running_accs:
        l = asyncio.ensure_future(sequence(acc))
        threads.append(l)
    if threads:
        await asyncio.wait([l for l in threads])



@bot.command(name="collect")
@authed
@loggedin
@is_collecting
async def collect(ctx : commands.Context, usr : str, target : str=None):
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    todelete = []
    usr = usr.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    stat = ",".join(acc.configs.types)
    if target == None:
        sent = await ctx.reply(content=f"Which page to collect posts from? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);target = msg.content.replace("@","").lower()
        if target == 'stop' :await ctx.send('Command Received. Stopping Process.');return                
    try:
        await ctx.send('Searching for target...')
        await acc.convert(target)
        sent = await ctx.reply(content=f"How many posts to collect? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);num = msg.content.lower()
        if num == 'stop':return await ctx.send('Command Received. Stopping Process.')
        try:num = int(num)
        except:return await ctx.reply("Invalid Number")
        sent = await ctx.reply(content=f"Minimum number of likes required? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);like = msg.content.lower()
        if like == 'stop' :return await ctx.send('Command Received. Stopping Process.')
        try:like = int(like)
        except:return await ctx.reply("Invalid Number")
        sent = await ctx.reply(content=f"Minimum number of comments required? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);comcount = msg.content.lower()
        if comcount == 'stop' :return await ctx.send('Command Received. Stopping Process.')
        try:comcount = int(comcount)
        except:return await ctx.reply("Invalid Number")
        await ctx.channel.delete_messages(todelete)
        await ctx.message.reply(f"Collecting **{stat}** for {usr}\nPage: {target}\nNumber of posts: {num}\nMinimum Likes: {like}\nMinimum Comments: {comcount}")
        acc.ctx.collecting_embed_id = None
        new_state = CollectingState(
            type=CollectingStateTypes.POSTING,
            posts_number=num,
            likes_number=like,
            comments_number=comcount,
            target_user=target
        )
        posts = await acc.searching_state(new_state)
        await ctx.reply(f'\n{len(posts)}x post(s) from {target} have been collected!')
        
    except InvalidUser:
        await ctx.send("Error: No such page found.")
    
    except PrivateUser:
        await ctx.send("Error: Target user is private")

    except Exception as e:
        await handle_posting_exceptions(acc, e)

    finally:
        acc.state.collect_state = None
        acc.ctx.collecting_embed_id = None
        await root.update_account(acc)







@bot.command(name = 'add')
@authed
@is_running
async def add(ctx : commands.Context, username : str ,pasw : str =None,fac : int=None, ):
    todelete = []
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    usr = username.lower()
    acc : Client =  await root.get_account(usr, table="backup")
    if pasw == None:
            sent = await ctx.reply(content="Type the password out (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);pasw = msg.content
            if pasw.lower() == 'stop':await ctx.send('Command Received. Stopping Process.');return
    if fac == None:
        sent = await ctx.reply(content="Type your 2fac code out, if you have one; If you do not have one, press '0' (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);fac= msg.content.lower()
        if fac == 'stop':await ctx.send('Command Received. Stopping Process.');return
    if fac == '0' or not fac.isdigit():
        fac = None
    else:
        fac = int(fac)

  

    await ctx.channel.delete_messages(todelete);
    await ctx.send("Logging in..")

    if acc:
        acc.password = pasw
        acc.clear_credentials()
    else:
        acc = Client(Account(username=usr, password=pasw,owner=str(ctx.author.id),ctx=Context(display_name=ctx.author.display_name,avatar_url=str(ctx.author.avatar_url), channel_id=str(ctx.channel.id))))
    try:
        if await acc.login(fac):
            running[acc.username]=acc
            await ctx.reply(f"{username} has been added to post bot :)\n")
    except ChallengeCodeRequired:
                await ctx.send("Challenge Code Required!")
                if not await acc.options():await ctx.reply('Something went wrong when getting security options!'); return
                for i in acc.mode:await ctx.send(i)
                sent = await ctx.reply(content="Type '0' or '1' for your preferred security code receiver (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);option = msg.content.lower()
                if option == 'stop':await ctx.send('Command Received. Stopping Process.'); return
                elif option not in str(acc.mode):await ctx.reply('Invalid number'); return
                if not await acc.send_code(option):await ctx.reply('Error Sending code!'); return
                sent = await ctx.reply(content="Code has been sent! Please type it here when you receive it (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);option = msg.content.lower()
                if option == 'stop' :await ctx.send('Command Received. Stopping Process.'); return
                if not await acc.enter_code(option):await ctx.reply('Invalid code!'); return
                await ctx.message.reply(f"Success! {username} has been added to post bot :)\n")
                running[acc.username]=acc
    except Exception as e:
        traceback.print_exc()
        print(acc.Json)
        await handle_login_exceptions(ctx, e)





@bot.command(name="start")
@authed
@loggedin
@is_posting
async def start(ctx : commands.Context, usr : str):
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    todelete = []
    usr = usr.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    if not acc.posts:
        return await ctx.reply(f"{usr} has zero posts! Please collect a few first.")
    await configss(ctx,usr)
    sent = await ctx.reply(content=f"Do you want to use these settings? Y/N (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);num = msg.content.lower()
    if num =='stop':return await ctx.send('Command Received. Stopping Process.')
    elif num != "y":
        sent = await ctx.reply(content=f"Do you want to repost captions? Y/N (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com= msg.content.lower()
        if com =='stop':return await ctx.send('Command Received. Stopping Process.')
        elif com == "n":
            if not acc.configs.captions:
                sent = await ctx.reply(content=f"Type the captions out for your posts; Separate each caption with a colon ':' (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com= msg.content.lower()
                if com =='stop':return await ctx.send('Command Received. Stopping Process.')
                acc.configs.captions=com.split(":")
                acc.configs.repost_caption = False
        else:
            acc.configs.repost_caption=True

        sent = await ctx.reply(content="Do you want to add hashtags? Y/N (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com = msg.content.lower()
        if com =='stop':return await ctx.send('Command Received. Stopping Process.')
        elif com == "y":
            if not acc.configs.hashtags:
                sent = await ctx.reply(content=f"Type the tags out for your posts; Separate each tagset with a colon ':' (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com= msg.content.lower()
                if com =='stop':return await ctx.send('Command Received. Stopping Process.')
                acc.configs.hashtags=com.split(":")
                acc.configs.use_tags=True
        else:acc.configs.use_tags=False

        sent = await ctx.reply(content="Toggle on Reels Mode? Y/N (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com = msg.content.lower()
        if com =='stop':return await ctx.send('Command Received. Stopping Process.')
        elif com == "y": acc.configs.reels_mode = True
        else: acc.configs.reels_mode=False

        sent = await ctx.reply(content="Post once every how many minutes? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com = msg.content.lower()
        if com =='stop':return await ctx.send('Command Received. Stopping Process.')
        try:com =int(com)
        except:return await ctx.reply("Invalid number!")
        acc.configs.delay = com * 60
    acc.paused=False
    acc.ctx.posting_embed_id = None
    await root.update_account(acc)
    await post_runner(acc)






@bot.command(name="collab")
@authed
@loggedin
async def collab(ctx : commands.Context, usr : str, target : str):
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    usr = usr.lower()
    target = target.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    other_acc : Client = running.get(target) or await root.get_account(target)
    if not other_acc:
        return await ctx.send(f"{target} is not currently logged in!")

    if target == "clear":
        acc.collab_acc = None
        acc.collab_id = None
        await root.update_account(acc)
        return await ctx.send(f"{usr} will no longer invite collaborators on posts.")
    
    if other_acc == acc.collab_acc:
        acc.collab_acc = None
        acc.collab_id = None
        await root.update_account(acc)
        return await ctx.send(f"{target} has been removed as {usr}'s collab account")

    
    acc.collab_id = other_acc.user_id
    acc.collab_acc = other_acc
    await root.update_account(acc)
    await ctx.send(f"{target} has been added as {usr}'s collab account. Use !collab clear to turn collabs off.")


@bot.command(name="invite")
@authed
@loggedin
async def invite(ctx : commands.Context, usr : str, target : str):
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    usr = usr.lower()
    target = target.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    if target == "clear":
        acc.collab_id = None
        await root.update_account(acc)
        return await ctx.send(f"{usr} will no longer invite collaborators on posts.")
    try:
        await ctx.send("Searching...")
        user_id = await acc.convert(target)
        acc.collab_id = user_id
        acc.collab_acc = None
        await root.update_account(acc)
        await ctx.send(f"{target} will now be invited to every post by {usr}. Use !invite clear to turn off invites.")
    except UserNotFound:
        await ctx.send(f"Error ({target}): This user does not exist")
    except Exception as e:
        traceback.format_exc()
        await ctx.send("Something went wrong...")





@bot.command(name = 'eng')
@authed
@loggedin
@is_deleting
@is_collecting
async def eng(ctx : commands.Context, usr : str, num : int = 0):
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    todelete = []
    usr = usr.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    sent = await ctx.reply(content=f"How many posts to delete? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);num = msg.content.lower()
    if num == 'stop':return await ctx.send('Command Received. Stopping Process.')
    try:num = int(num)
    except:return await ctx.reply("Invalid Number")
    sent = await ctx.reply(content=f"Delete posts under how many likes? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);like = msg.content.lower()
    if like == 'stop':return await ctx.send('Command Received. Stopping Process.')
    try:like = int(like)
    except:return await ctx.reply("Invalid Number")
    sent = await ctx.reply(content=f"Delete posts under how many comments? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);com = msg.content.lower()
    if com == 'stop':return await ctx.send('Command Received. Stopping Process.')
    try:com = int(com)
    except:return await ctx.reply("Invalid Number")
    sent = await ctx.reply(content=f"Delete posts older than how many hours? (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);hours = msg.content.lower()
    if hours == 'stop' :return await ctx.send('Command Received. Stopping Process.')
    try:hours = int(hours)
    except:return await ctx.reply("Invalid Number")
    sent = await ctx.reply(content=f"Type out the delete speed in seconds (Type 'Stop' to cancel)");todelete.append(sent);msg = await bot.wait_for("message", check=check);todelete.append(msg);delay= msg.content.lower()
    if delay == 'stop' :return await ctx.send('Command Received. Stopping Process.')
    try:delay = int(delay)
    except:return await ctx.reply("Invalid Number")
    await ctx.channel.delete_messages(todelete)
    await ctx.message.reply(f"Deleting posts for {usr}\nNumber of posts: {num}\nDelete Delay: {delay} Seconds\nDeleting Under {like} Likes")
    await ctx.send('Searching...')
    acc.ctx.collecting_embed_id = None
    new_state = CollectingState(
        type=CollectingStateTypes.DELETING,
        posts_number=num,
        likes_number=like,
        comments_number=com,
        delay=delay,
        age=hours
    )
    await acc.delete_state(new_state)
    acc.ctx.deleting_embed_id = None
    acc.state.collect_state=None
    acc.state.delete_state=None
    await root.update_account(acc)



@bot.command(name="add_backup")
@authed
@loggedin
async def add_backup(ctx : commands.Context, usr : str, target : str, number : int = 99999):
    usr = usr.lower()
    target = target.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    logs = await acc.logs
    other_acc : Client = running.get(target) or await root.get_account(target)
    if not other_acc:
        return await ctx.reply(f"{target} is not currently logged in!")
    new_posts = [post for post in other_acc.posts if post.pk not in [post.pk for post in acc.posts] and str(post.pk) not in logs]
    new_posts = new_posts[:number]
    acc.posts.extend(new_posts)
    await root.update_account(acc)
    await ctx.reply(f"{len(new_posts)}x posts have been transferred to {usr}")




@bot.command(name="remove_backup")
@authed
@loggedin
async def add_backup(ctx : commands.Context, usr : str, target : str = None):
    usr = usr.lower()
    target = target.lower()
    acc : Client = running.get(usr) or await root.get_account(usr)
    other_acc : Client = running.get(target) or await root.get_account(target)
    if not other_acc:
        return await ctx.reply(f"{target} is not currently logged in!")
    acc.posts = [post for post in acc.posts if post.pk not in [post.pk for post in other_acc.posts]]
    await root.update_account(acc)
    await ctx.reply(f"All backup posts from {target} have been removed from {usr}")

    
