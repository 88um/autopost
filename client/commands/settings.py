from configs import *
from utils import *
from decorators import *
from models.target import Target
from client import Client 
from exceptions import *
from models.enums.media_types import MediaTypes


@bot.command(name = 'clean')
@authed
async def clear(ctx : commands.Context, amount = 5):
    await ctx.channel.purge(limit=amount)


@bot.command(name = 'delay')
@authed
@loggedin
async def delay(ctx : commands.Context, usr : str, num : int =None):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if num == None:
		sent = await ctx.reply(content="Type the new delay out--in minutes (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);num = msg.content
		if num.lower() == 'stop':await ctx.send('Command Received. Stopping Process.');return
	try:num =int(num)
	except:await ctx.reply("Invalid Number!");return
	acc.configs.delay = num * 60
	await root.update_account(acc)
	await ctx.reply(f'Post delay for @{usr} has been updated to every {round(num)} minutes! ')



@bot.command(name = 'auto')
@authed
@loggedin
async def auto(ctx : commands.Context, usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if not acc.configs.auto_refill:
		if not acc.configs.auto_refill_targets:
			return await ctx.reply("You have to add post targets first using !add_target command!")
		await ctx.reply(f"Automatic post refilling for {usr} has been enabled. Use the same command again if you wish to turn it off.")
	else:
		await ctx.reply(f"Automatic post refilling for {usr} has been disabled. Use the same command again if you wish to turn it back on.")

	acc.configs.auto_refill = not acc.configs.auto_refill
	await root.update_account(acc)


@bot.command(name = 'relogin')
@authed
@loggedin
async def auto(ctx : commands.Context, usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if not acc.relogin:
		await ctx.reply(f"Automatic relogin for {usr} has been enabled. Use the same command again if you wish to turn it off.")
	else:
		await ctx.reply(f"Automatic relogin for {usr} has been disabled. Use the same command again if you wish to turn it back on.")

	acc.relogin = not acc.relogin
	await root.update_account(acc)


@bot.command(name = 'use_tags')
@authed
@loggedin
async def use_tags(ctx : commands.Context, usr : str):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if not acc.configs.use_tags:
		if not acc.configs.hashtags:
			sent = await ctx.reply(content=f"Type the tags out for your posts; Separate each tagset with a colon ':' (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com= msg.content.lower()
			if com =='stop':return await ctx.send('Command Received. Stopping Process.')
			com = filter_channel_ids(com)
			acc.configs.hashtags = com.split(":")
		await ctx.reply(f"Hashtag usage for {usr} has been enabled. Use the same command again if you wish to turn it off.")
	else:
		await ctx.reply(f"Hashtag usage for {usr} has been disabled. Use the same command again if you wish to turn it back on.")
	
	acc.configs.use_tags = not acc.configs.use_tags
	await root.update_account(acc)



@bot.command(name = 'reels_mode')
@authed
@loggedin
async def reels_mode(ctx : commands.Context, usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if not acc.configs.reels_mode:
		await ctx.reply(f"Reels mode for {usr} has been enabled. When active, all photos will be posted as one second reels. Use the same command again if you wish to turn it off.")
	else:
		await ctx.reply(f"Reels mode for {usr} has been disabled. Use the same command again if you wish to turn it back on.")

	acc.configs.reels_mode = not acc.configs.reels_mode
	await root.update_account(acc)
	

@bot.command(name = 'caps')
@authed
@loggedin
async def auto(ctx : commands.Context, usr : str):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if not acc.configs.repost_caption:
		if not acc.configs.captions:
			sent = await ctx.reply(content=f"Type the captions out for your posts; Separate each caption with a colon ':' (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com= msg.content.lower()
			if com =='stop':return await ctx.send('Command Received. Stopping Process.')
			com = filter_channel_ids(com)
			acc.configs.captions = com.split(":")
		await ctx.reply(f"Caption reposting for {usr} has been enabled. Use the same command again if you wish to turn it back off.")
	else:
		await ctx.reply(f"Caption reposting for {usr} has been disabled. Use the same command again if you wish to turn it on.")

	acc.configs.repost_caption = not acc.configs.repost_caption
	await root.update_account(acc)
	

@bot.command(name = 'targets')
@authed
@loggedin
async def targets(ctx : commands.Context, usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	targets = acc.configs.auto_refill_targets
	await ctx.send(f"Current target list for {usr}:\n-----------------\n")
	for item in targets:
		await ctx.send(f"Page: {item.user}\nLikes: {item.likes}\nComments: {item.comments}")
		await ctx.send("\n-----------------\n")
			


@bot.command(name = 'add_target')
@authed
@loggedin
async def add_target(ctx : commands.Context, usr : str, *targets):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	users = list(targets)
	users = [user.lower() for user in users if user.lower() not in [target.user.lower() for target in acc.configs.auto_refill_targets]]
	await ctx.send("Searching...")
	for user in users:
		try:

			user_id = await acc.convert(user)
			await acc.user_medias(user_id)
			sent = await ctx.reply(content=f"({user}) Type the minimum amount of likes required (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);lik= msg.content.lower()
			if lik =='stop':return await ctx.send('Command Received. Stopping Process.')
			lik = int(lik)
			sent = await ctx.reply(content=f"({user}) Type the minimum amount of comments required (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com= msg.content.lower()
			if com =='stop':return await ctx.send('Command Received. Stopping Process.')
			com = int(com)
			acc.configs.auto_refill_targets.append(Target(user=user,likes=lik, comments=com))
			await root.update_account(acc)
			await ctx.reply(f"Done target user: {user} added!")
		except UserNotFound:await ctx.reply(f"Error ({user}): No such user found")
		except PrivateUser: await ctx.reply(f"Error ({user}): This user is private!")
		except IndexError:
			return await ctx.send("Invalid syntax! Please use: !add_target nba ulzi espn")
		except ValueError:return await ctx.reply("Invalid number! Please try again")
		except Exception as e:
			traceback.print_exc()
			return await ctx.reply("Something went wrong...")
	
	if users:await ctx.reply("Done targets added!")
	else:await ctx.reply("**Syntax:** !add_target <my_user> nba espn sportscenter")
	




@bot.command(name = 'remove_target')
@authed
@loggedin
async def remove_target(ctx : commands.Context, usr : str, *args):
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	users = list(args)
	users = [user.lower() for user in users if user.lower() in [target.user.lower() for target in acc.configs.auto_refill_targets]]
	new_targs = [target for target in acc.configs.auto_refill_targets if target.user.lower() not in users]
	if usr == 'all':
		acc.configs.auto_refill_targets = []
		acc.configs.auto_refill = False
		await ctx.reply(f"All targets for {usr} have been cleared")
	else:
		acc.configs.auto_refill_targets = new_targs
		if len(new_targs) == 0:acc.configs.auto_refill=False
		await ctx.reply(f"Done targets have been removed!")
	await root.update_account(acc)


@bot.command(name="types")
@authed
@loggedin
async def types(ctx : commands.Context, usr : str, *args):
	all_types = [MediaTypes.ALBUM, MediaTypes.PIC, MediaTypes.REEL]
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	types= " ".join(args[:])
	if not types:
		available_types = [option.name for option in all_types if option not in [item.name for item in acc.configs.types]]
		await ctx.reply("Your current report types: **{}**".format(", ".join([item.name for item in acc.configs.types])))
		await ctx.send("Available report types you can add: **{}**".format(", ".join(available_types)))
		return
	types = types.lower().split(" ")
	if "all" in types:
		acc.configs.types = all_types
	elif "pic" not in types and "reel" not in types and "album" not in types:
		return await ctx.reply("*Syntax: !types reel pic album all*")
	else:
		acc.configs.types.clear()
		if "pic" in types and MediaTypes.PIC not in acc.configs.types:
			acc.configs.types.append(MediaTypes.PIC)
		if "reel" in types:
			acc.configs.types.append(MediaTypes.REEL)
		if "album" in types:
			acc.configs.types.append(MediaTypes.ALBUM)
	await ctx.reply("Successfully updated media types!\n*-Your current media types:* **{}**".format(", ".join([item.name for item in acc.configs.types])))
	await root.update_account(acc)
	



@bot.command(name = 'configs')
@authed
@loggedin
async def configss(ctx : commands.Context, usr : str):
	customer = await root.get_customer(ctx.author.id)
	accounts = customer.accounts
	usr = usr.lower()
	if usr == "all":
		await ctx.send("Configs for all accounts:\n------------\n")
		for acc in accounts:
			status = "Logged In "
			running_acc : Client = acc
			tags =(acc.configs.hashtags[:2]) 
			caps = (acc.configs.captions[:5]) 
			targets = (acc.configs.auto_refill_targets[:5])
			types = ", ".join(acc.configs.types)
			delay = round(acc.configs.delay / 60)
			if running_acc.is_collecting:
				status = "Collecting Posts"
			if running_acc.is_deleting:
				status = "Deleting Posts"
			if running_acc.is_posting:
				status = "Posting"
			if running_acc.paused:
				status = "Paused"
			auto = "On" if acc.configs.auto_refill else "Off"
			reels_mode = "On" if acc.configs.reels_mode else "Off"
			cap_repost = "On" if acc.configs.repost_caption else "Off"
			post_tags = "On" if acc.configs.use_tags else "Off"
			invites = "On" if acc.collab_id else "Off"
			collabs = "@"+acc.collab_acc.username if acc.collab_acc else "Off"
			num_posts = len(acc.posts)

			embed=discord.Embed(title=f"{acc.username}'s Current Settings", url=f"https://instagram.com/{acc.username}", description=f"**Status:** {status}\n-\n**Auto-Refill:** {auto}\n-\n**Reels Mode:** {reels_mode}\n-\n**Use Tags:** {post_tags} \n-\n**Repost Captions: **{cap_repost}\n-\n**Invites:** {invites}\n-\n**Collabs:** {collabs}\n-\n**Upload Delay:** {delay} Min\n-\n**Captions**: {caps}\n-\n**Tags**: {tags}\n-\n**Types:** {types} \n-\n**Targets:** {targets}\n-\n**Posts:** {num_posts}", color=discord.Color.random())
			embed.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
			file = discord.File(await running_acc.pfp, filename="image.jpg")
			embed.set_thumbnail(url="attachment://image.jpg")
			await ctx.send(embed=embed,file=file)
			
		

	else:
		acc : Client = running.get(usr) or await root.get_account(usr)
		status = "Logged In"
		tags =(acc.configs.hashtags[:2]) 
		caps = (acc.configs.captions[:5]) 
		targets = (acc.configs.auto_refill_targets[:5])
		types = ", ".join(acc.configs.types)
		delay = round(acc.configs.delay / 60)
		if acc.is_collecting:
			status = "Collecting Posts"
		if acc.is_deleting:
			status = "Deleting Posts"
		if acc.is_posting:
			status = "Posting"
		if acc.paused:
			status = "Paused"
		auto = "On" if acc.configs.auto_refill else "Off"
		reels_mode = "On" if acc.configs.reels_mode else "Off"
		cap_repost = "On" if acc.configs.repost_caption else "Off"
		post_tags = "On" if acc.configs.use_tags else "Off"
		invites = "On" if acc.collab_id else "Off"
		collabs = "@"+acc.collab_acc.username if acc.collab_acc else "Off"
		num_posts = len(acc.posts)
		embed=discord.Embed(title=f"{acc.username}'s Current Settings", url=f"https://instagram.com/{acc.username}", description=f"**Status:** {status}\n-\n**Auto-Refill:** {auto}\n-\n**Reels Mode:** {reels_mode}\n-\n**Use Tags:** {post_tags} \n-\n**Repost Captions: **{cap_repost}\n-\n**Invites:** {invites}\n-\n**Collabs:** {collabs}\n-\n**Upload Delay:** {delay} Min\n-\n**Captions**: {caps}\n-\n**Tags**: {tags}\n-\n**Types:** {types} \n-\n**Targets:** {targets}\n-\n**Posts:** {num_posts}", color=discord.Color.random())
		embed.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
		file = discord.File(await acc.pfp, filename="image.jpg")
		embed.set_thumbnail(url="attachment://image.jpg")
		await ctx.send(embed=embed, file=file)





	

	