from utils import *
from configs import *
from decorators import *



@bot.command(name='help')
@authed
async def help(ctx : commands.Context):
	embed=discord.Embed(title="Slime Auto-Post Bot Commands 1/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed.add_field(name="**!add <user> <pass>**\n\n", value="Adds a username to the auto-post bot; 2fac code optional\n-\n")
	embed.add_field(name="**!start <user> **\n\n", value="Starts posting to a user/all accounts with saved data\n-\n")
	embed.add_field(name="**!collab <user> <target>**\n\n", value="Run collab posts with another logged in account\n-\n")
	embed.add_field(name="**!invite <user> <target> **\n\n", value="Send post invites to any account\n-\n")
	embed.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")

	embed1=discord.Embed(title="Slime Auto-Post Bot Commands 2/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed1.add_field(name="**!eng <user>**\n\n ", value="Delete posts on your page\n-\n", inline=True)
	embed1.add_field(name="**!delete <user>**\n\n ", value="Deletes a users saved data\n-\n", inline=True)
	embed1.add_field(name="**!stop <user>/all**\n\n", value="Stops a username from collecting/posting/deleting; Still Keeps saved data\n-\n")
	embed1.add_field(name="**!collect <user> <target> **\n\n", value="Collects posts from a page of your choice\n-\n")
	embed1.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed1.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")

	embed2=discord.Embed(title="Slime Auto-Post Bot Commands 3/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed2.add_field(name="**!edit <user>**\n\n ", value="Edits saved data for a username\n-\n", inline=True)
	embed2.add_field(name="**!show <user>**\n\n ", value="Shows next post for a user\n-\n", inline=True)
	embed2.add_field(name="**!posts <user>**\n\n ", value="Returns number of posts collected for a user\n-\n", inline=True)
	embed2.add_field(name="**!delay <user>**\n\n ", value="Edit the post delay for a user\n-\n", inline=True)
	embed2.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed2.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")
	
	embed3=discord.Embed(title="Slime Auto-Post Bot Commands 4/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed3.add_field(name="**!clear <user> <number>**\n\n ", value="Clears all/specific number of posts collected for a user\n-\n", inline=True)
	embed3.add_field(name="**!clean <number>**\n\n ", value="Clears specific number of messages in your channel\n-\n", inline=True)
	embed3.add_field(name="**!resume <user>**\n\n ", value=" Resumes posts for a user\n-\n", inline=True)
	embed3.add_field(name="**!pause <user>**\n\n ", value=" Pauses User From posts\n-\n", inline=True)
	embed3.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed3.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")

	embed4=discord.Embed(title="Slime Auto-Post Bot Commands 5/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed4.add_field(name="**!configs <user> **\n\n ", value="Sends configs for a specified target user", inline=True)
	embed4.add_field(name="**!upload <user> <attachment>**\n\n ", value="Manually adds an attachment file to a user's list of posts\n-\n", inline=True)
	embed4.add_field(name="**!post <user> <attachment>**\n\n ", value="Manually posts an attachment file to a user's page\n-\n", inline=True)
	embed4.add_field(name="**!auto <user> **\n\n ", value="Turns on/off automatic post refilling for a user\n-\n", inline=True)
	embed4.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed4.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")

	embed5=discord.Embed(title="Slime Auto-Post Bot Commands 6/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed5.add_field(name="**!types <user> <types>**\n\n ", value="Sets target media types to collect for a user; Can be used alone to check a user's types.", inline=True)
	embed5.add_field(name="**!add_backup <user> <target>**\n\n ", value="Adds backup posts to a user's post list; Can be used to transfer specific posts too\n-\n", inline=True)
	embed5.add_field(name="**!remove_backup <user> <target>**\n\n ", value="Removes backup posts from a user's post list; Can be used to remove specific posts too\n-\n", inline=True)
	embed5.add_field(name="**!caps <user>**\n\n ", value="Turns on/off caption reposting\n-\n", inline=True)
	embed5.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed5.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")

	embed6=discord.Embed(title="Slime Auto-Post Bot Commands 7/7", url="https://t.me/crackled", color=discord.Color.blue())
	embed6.add_field(name="**!targets <user>**\n\n ", value="Checks a user's post targets", inline=True)
	embed6.add_field(name="**!add_target <user> <target>**\n\n ", value="Adds a target for auto-refilling posts\n-\n", inline=True)
	embed6.add_field(name="**!remove_target <user> <target>/all**\n\n ", value="Removes a target for auto-refilling posts\n-\n", inline=True)
	embed6.add_field(name="**!use_tags <user>**\n\n ", value="Turns on/off hashtags posting\n-\n", inline=True)
	embed6.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
	embed6.set_thumbnail(url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToKJSIK1XT9oT8QXZVg_sBkcSYyM1ZBtZ9og&usqp=CAU")

	embeds = [embed, embed1, embed2, embed3, embed4, embed5, embed6]


	total_pages = len(embeds)
	current_page = 0

	message = await ctx.send(embed=embeds[current_page])

	await message.add_reaction('⬅️')  # Arrow left emoji
	await message.add_reaction('➡️')  # Arrow right emoji

	def check(reaction, user):
		return user == ctx.author and str(reaction.emoji) in ['⬅️', '➡️']

	while True:
		try:
			reaction, user = await bot.wait_for('reaction_add', timeout=60.0, check=check)

			if str(reaction.emoji) == '⬅️':
				current_page = (current_page - 1) % total_pages
				await message.edit(embed=embeds[current_page])

			elif str(reaction.emoji) == '➡️':
				current_page = (current_page + 1) % total_pages
				await message.edit(embed=embeds[current_page])

			await message.remove_reaction(reaction, user)

		except asyncio.TimeoutError:
			break



@bot.command(name = "stop")
@authed
@loggedin
async def stop(ctx : commands.Context, usr : str):
	customer = await root.get_customer(ctx.author.id)
	accounts = customer.accounts
	usr = usr.lower()
	if usr == "all":
		for acc in accounts:
			running_acc : Client = running.get(acc.username)
			if running_acc:
				running_acc.state.clear()
				await root.update_account(running_acc)
				await ctx.send(f"All actions for {acc.username} have been stopped!")
		await ctx.reply("Actions for all users have been stopped!")
	else:
		acc : Client = running.get(usr) or await root.get_account(usr)
		if acc.is_collecting:
			acc.state.collect_state = None
			await ctx.reply(f"Post searching for {usr} has been stopped.")
		elif acc.is_deleting:
			acc.state.delete_state = None
			await ctx.reply(f"Post deleting for {usr} has been stopped.")
		elif acc.is_posting:
			acc.state.posting_state = None
			await ctx.reply(f"Posting for {usr} has been stopped.")
		else:
			return await ctx.reply(f"{usr} is not running right now.")
		await root.update_account(acc)



@bot.command(name = "delete")
@authed
@loggedin
async def stop(ctx : commands.Context, usr : str):
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	if acc.is_collecting:
		acc.state.collect_state = None
		await ctx.reply(f"Post searching for {usr} has been stopped.")
	if acc.is_deleting:
		acc.state.delete_state = None
		await ctx.reply(f"Post deleting for {usr} has been stopped.")
	if acc.is_posting:
		acc.state.posting_state = None
		await ctx.reply(f"Posting for {usr} has been stopped.")
	
	running.pop(usr, None)
	await ctx.reply(f"{usr}'s data has successfully been deleted.")
	await root.delete_account(acc.username)


@bot.command(name = 'check')
@authed
@loggedin
async def check(ctx : commands.Context, usr : str):
	customer = await root.get_customer(ctx.author.id)
	accounts = customer.accounts
	status = "Logged In"
	usr = usr.lower()
	if usr == "all":
		await ctx.send("Checking for all accounts:\n------------\n")
		for acc in accounts:
			status = "Logged In"
			running_acc : Client = acc
			if running_acc.is_collecting:
				status = "Collecting Posts"
			if running_acc.is_deleting:
				status = "Deleting Posts"
			if running_acc.is_posting:
				status = "Posting"
			if running_acc.paused:
				status = "Paused"
			embed=discord.Embed(title=f"{acc.username}'s Current Status", url="https://t.me/crackled", description=f"**Status:** {status}\n-\n**Upload Delay:** {round(running_acc.configs.delay/60)} Min\n-\n**Media Types:** {[item.name for item in running_acc.configs.types]}\n-\n**Auto-Refill:** {running_acc.configs.auto_refill}\n-\n**Posts:** {len(running_acc.posts)}", color=discord.Color.random())
			embed.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
			file = discord.File(await running_acc.pfp, filename="image.jpg")
			embed.set_thumbnail(url="attachment://image.jpg")
			await ctx.send(embed=embed,file=file)
	else:
		running_acc : Client = running.get(usr) or await root.get_account(usr)
		if running_acc.is_collecting:
				status = "Collecting Posts"
		if running_acc.is_deleting:
			status = "Deleting Posts"
		if running_acc.is_posting:
			status = "Posting"
		if running_acc.paused:
			status = "Paused"
		embed=discord.Embed(title=f"{usr}'s Current Status", url="https://t.me/crackled", description=f"**Status:** {status}\n-\n**Upload Delay:** {round(running_acc.configs.delay/60)} Min\n-\n**Media Types:** {[item.name for item in running_acc.configs.types]}\n-\n**Auto-Refill:** {running_acc.configs.auto_refill}\n-\n**Posts:** {len(running_acc.posts)}", color=discord.Color.random())
		embed.set_author(name=ctx.author.display_name,  icon_url=ctx.author.avatar_url)
		file = discord.File(await running_acc.pfp, filename="image.jpg")
		embed.set_thumbnail(url="attachment://image.jpg")
		await ctx.send(embed=embed,file=file)

	
	


@bot.command(name='edit')
@authed
@loggedin
async def edit(ctx : commands.Context, usr : str):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	await ctx.reply(content="Edit Captions or Tags? (C/T)");msg = await bot.wait_for("message", check=check);com = msg.content.lower()
	if com == 'stop':await ctx.send('Command Received. Stopping Process.');return
	if com == 'c':
		await ctx.send(acc.configs.captions)
		await ctx.reply(content="Do you want to edit the current list? (Y/N)");msg = await bot.wait_for("message", check=check);answer = msg.content.lower()
		if answer == 'n' or answer=="stop":await ctx.send('Command Received. Stopping Process.');return
		await ctx.reply(content="Type the captions out; Separate each captions with a colon ':' (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com = msg.content
		if com.lower() == 'stop':await ctx.send('Command Received. Stopping Process.');return
		com = filter_channel_ids(com)
		acc.configs.captions = com.split(":")
		await ctx.reply("Done captions updated.")
	else:
		await ctx.send(acc.configs.hashtags)
		await ctx.reply(content="Do you want to edit the current list? (Y/N)");msg = await bot.wait_for("message", check=check);answer = msg.content.lower()
		if answer == 'n' or answer=="stop":await ctx.send('Command Received. Stopping Process.');return
		await ctx.reply(content="Type the hashtags out; Separate each tagset with a colon ':' (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com = msg.content
		if com.lower() == 'stop':await ctx.send('Command Received. Stopping Process.');return
		com = filter_channel_ids(com)
		acc.configs.hashtags = com.split(":")
		await ctx.reply("Done hashtags updated.")
	await root.update_account(acc)



	
@bot.command(name = 'pause')
@authed
@loggedin
async def pause(ctx : commands.Context,usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if acc.paused:
		return await ctx.reply(f"{usr} is already paused!")
	acc.paused = True
	await root.update_account(acc)
	await ctx.reply(f"{usr} has been paused!")
	
	
@bot.command(name = 'posts')
@authed
@loggedin
async def posts(ctx : commands.Context,usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	await ctx.send(f"Total posts: {len(acc.posts)}")


@bot.command(name = 'resume')
@authed
@loggedin
async def resume(ctx : commands.Context ,usr : str):
	usr = usr.lower()
	acc = running.get(usr) or await root.get_account(usr)
	if not acc.paused:
		return await ctx.reply(f"{usr} is not paused!")
	else:
		acc.paused = False
		await root.update_account(acc)
		await ctx.reply(f"Posts for {usr} have been resumed")




@bot.command(name = 'pauses')
@authed
async def pauses(ctx : commands.Context):
	customer = await root.get_customer(ctx.author.id)
	accounts = customer.accounts
	paused = [acc.username for acc in accounts if acc.paused]
	if not paused:
		return await ctx.send("You have no accounts ucrrently paused!")
	await ctx.send("Currently paused accounts\n-------------------\n")
	await ctx.send("\n".join(paused))


@bot.command(name = 'clear')
@authed
@loggedin
async def clear(ctx : commands.Context, usr : str, num : int =None):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	done = 0
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	if not acc.posts:
		return await ctx.send(f"{usr} has no posts left to remove!")
	if num == None:
				await ctx.reply(content=f"Type the number of posts to delete. {usr} currently has {len(posts)} posts. (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);num = msg.content
				if num.lower() == 'stop':await ctx.send('Command Received. Stopping Process.');return
	try:
		num =int(num)
		if num > len(acc.posts):
			raise Exception
	except:
		return await ctx.reply("Invalid Number!")


	del acc.posts[:num]
	await root.update_account(acc)
	return await ctx.reply(f"Succesfully removed {num} post(s) from {usr}.")


@bot.command(name = 'show')
@authed
@loggedin
async def show(ctx : commands.Context, usr : str, num : int = 0):
	def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
	num = int(num)
	num = 0 if num == 0 else num - 1
	usr = usr.lower()
	acc : Client = running.get(usr) or await root.get_account(usr)
	if not acc.posts:
		return await ctx.send("No posts left to show!")
	while num < len(acc.posts):
		try:
			indexed = acc.posts[num]
			await ctx.send(f"Sending #{num+1} post in line.\nPost type: {indexed.media_type.name.capitalize()}\nOwner: {indexed.user.username}\n-------------------\n")
			files = await acc.show(indexed)
			for file in files:
				try:await ctx.send(file=file)
				except:await ctx.send("File is too large to send!")
			sent = await ctx.reply(content="Do you want to delete this post? (Y/N)");msg = await bot.wait_for("message", check=check);com = msg.content
			if com.lower() == 'stop' or com == 'Stop':await ctx.send('Command Received. Stopping Process.');return
			elif com.lower() == 'y':
				try:del acc.posts[num]
				except:pass
				await root.update_account(acc)
				await ctx.reply("Post has successfully been deleted.")
			await ctx.reply("Alright! Do you want to see the next post? (Y/N) ");msg = await bot.wait_for("message", check=check);com = msg.content
			if com.lower() == 'stop' or com.lower() == 'n':await ctx.send('Command Received. Stopping Process.');return
			elif com.lower() != 'y':await ctx.send('Command Received. Stopping Process.');return
			elif com.lower() == 'y':num+=1;
		except Exception as e:
			traceback.print_exc()
			await ctx.reply("Something went wrong...")
			break
	await ctx.send(f"There exists no more posts after #{num}")


	


