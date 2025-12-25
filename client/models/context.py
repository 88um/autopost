import pytz, discord
from .basemodels import BaseModels
from .enums.collecting_types import CollectingStateTypes
from typing import Optional
from configs import bot
from discord import Embed
from datetime import datetime



class Context(BaseModels):
    display_name : str
    avatar_url : str
    channel_id : Optional[str] 
    client_last_message_id : Optional[str] 
    posting_embed_id : Optional[str] 
    deleting_embed_id : Optional[str] 
    collecting_embed_id : Optional[str] 
    

    @property
    def channel(self):
        return bot.get_channel(int(self.channel_id))

    @property
    async def message(self):
        if not self.client_last_message_id: return None
        return await self.channel.fetch_message(int(self.client_last_message_id))
    
    @property
    async def delete_embed(self):
        if not self.deleting_embed_id: return None
        return await self.channel.fetch_message(int(self.deleting_embed_id))
    
    @property
    async def posting_embed(self):
        if not self.posting_embed_id: return None
        return await self.channel.fetch_message(int(self.posting_embed_id))

    @property
    async def collecting_embed(self):
        if not self.collecting_embed_id: return None
        return await self.channel.fetch_message(int(self.collecting_embed_id))


    def clear(self):
        self.channel_id : Optional[str]  = None
        self.client_last_message_id : Optional[str] = None
        self.posting_embed_id : Optional[str] = None
        self.deleting_embed_id : Optional[str] = None
        self.collecting_embed_id : Optional[str] = None

    async def send_posting_embed(self, acc):
        time = datetime.now(pytz.timezone('America/Chicago')).strftime("%I:%M %p").lstrip("0")
        delay = acc.configs.delay
        auto = acc.configs.auto_refill
        self.channel_id = (await acc.channel).id

        if not await self.posting_embed:
            embed = Embed(title=f"Auto-Posting For {acc.username}", url=f"https://instagram.com/{acc.username}", color=discord.Color.random())
            embed.add_field(name=f"**Status: **Uploading First Post...\n\n", value="\n-\n")
            embed.add_field(name=f"**Done: **{0}\n\n", value="\n-\n")
            embed.add_field(name=f"**Error: **{0}\n\n", value="\n-\n")
            embed.add_field(name=f"**Upload Delay: **Every {round(delay/60)} Minutes\n\n", value="\n-\n")
            embed.add_field(name=f"**Posts Left: **{len(acc.posts)}\n\n", value="\n-\n")
            embed.set_author(name=self.display_name,  icon_url=self.avatar_url)
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            message = await self.channel.send(embed=embed,file=file)
            self.posting_embed_id = message.id
        else:
            embed = Embed(title=f"Auto-Posting For {acc.username}", url=f"https://instagram.com/{acc.username}", color=discord.Color.random())
            embed.add_field(name=f'**Auto-Refill: **{"On" if auto else "Off"}\n\n', value="\n-\n")
            embed.add_field(name=f"**Done: **{acc.state.posting_state.done or 0}\n\n", value="\n-\n")
            embed.add_field(name=f"**Error: **{acc.state.posting_state.error or 0}\n\n", value="\n-\n")
            embed.add_field(name=f"**Posts Left: **{len(acc.posts)}\n\n", value="\n-\n")
            embed.add_field(name=f"**Upload Delay: **Every {round(delay/60)} Minutes\n\n", value="\n-\n")
            embed.set_author(name=self.display_name,  icon_url=self.avatar_url)
            embed.set_footer(text="Started by {} | Updated Today {}".format(self.display_name,time))
            posting_embed = await self.posting_embed
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            await posting_embed.edit(embed=embed)


    async def send_deleting_embed(self, acc):
        time = datetime.now(pytz.timezone('America/Chicago')).strftime("%I:%M %p").lstrip("0")
        delay = acc.state.delete_state.delay
        done = acc.state.delete_state.done
        error = acc.state.delete_state.error
        posts = acc.state.delete_state.posts
        self.channel_id = (await acc.channel).id

        embed = Embed(title=f"Auto-Deleting For {acc.username}", url=f"https://instagram.com/{acc.username}", color=discord.Color.random())
        embed.add_field(name=f"**Done: **{done}\n\n", value="\n-\n")
        embed.add_field(name=f"**Error: **{error}\n\n", value="\n-\n")
        embed.add_field(name=f"**Delete Delay: **Every {round(delay/60)} Minutes\n\n", value="\n-\n")
        embed.add_field(name=f"**Posts Left: **{len(posts)}\n\n", value="\n-\n")
        embed.set_author(name=self.display_name,  icon_url=self.avatar_url)
        embed.set_footer(text="Started by {} | Updated Today {}".format(self.display_name,time))
        if not await self.delete_embed:
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            message = await self.channel.send(embed=embed,file=file)
            self.deleting_embed_id = message.id
        else:
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            channel = await self.delete_embed
            await channel.edit(embed=embed)

    
    async def send_collecting_embed(self, acc):
        if acc.state.collect_state.type == CollectingStateTypes.DELETING:
            return await self.send_collecting_embed_delete(acc)
        time = datetime.now(pytz.timezone('America/Chicago')).strftime("%I:%M %p").lstrip("0")
        posts_number = acc.state.collect_state.posts_number
        likes_number = acc.state.collect_state.likes_number
        comments_number = acc.state.collect_state.comments_number
        posts = acc.state.collect_state.posts
        target_user = acc.state.collect_state.target_user
        self.channel_id = (await acc.channel).id

        embed = Embed(title=f"Collecting For {acc.username}", url=f"https://instagram.com/{acc.username}", color=discord.Color.random())
        embed.add_field(name=f"**Target User: **{target_user}\n\n", value="\n-\n")
        embed.add_field(name=f"**Min. Likes: **{likes_number} Likes\n\n", value="\n-\n")
        embed.add_field(name=f"**Min. Comments: **{comments_number} Comments\n\n", value="\n-\n")
        embed.add_field(name=f"**Posts Found: **{len(posts)}/{posts_number}\n\n", value="\n-\n")
        embed.set_author(name=self.display_name, icon_url=self.avatar_url)
        embed.set_footer(text="Started by {} | Updated Today {}".format(self.display_name, time))

        if not await self.collecting_embed:
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            message = await self.channel.send(file=file, embed=embed)
            self.collecting_embed_id = message.id
        else:
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            channel = await self.collecting_embed
            await channel.edit(embed=embed)
  

    
    async def send_collecting_embed_delete(self, acc):
        time = datetime.now(pytz.timezone('America/Chicago')).strftime("%I:%M %p").lstrip("0")
        posts_number = acc.state.collect_state.posts_number
        likes_number = acc.state.collect_state.likes_number
        comments_number = acc.state.collect_state.comments_number
        posts = acc.state.collect_state.posts
        age = acc.state.collect_state.age
        self.channel_id = (await acc.channel).id


        embed = Embed(title=f"Collecting Low Engagement Posts For {acc.username}", url=f"https://instagram.com/{acc.username}", color=discord.Color.random())
        embed.add_field(name=f"**Posts Under: **{likes_number} Likes\n\n", value="\n-\n")
        embed.add_field(name=f"**Posts Under: **{comments_number} Comments\n\n", value="\n-\n")
        embed.add_field(name=f"**Posts Older Than: **{age} Hours\n\n", value="\n-\n")
        embed.add_field(name=f"**Posts Found: **{len(posts)}/{posts_number}\n\n", value="\n-\n")
        embed.set_author(name=self.display_name,  icon_url=self.avatar_url)
        embed.set_footer(text="Started by {} | Updated Today {}".format(self.display_name,time))
        if not await self.collecting_embed:
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            message = await self.channel.send(embed=embed,file=file)
            self.collecting_embed_id = message.id
        else:
            file = discord.File(await acc.pfp, filename="image.jpg")
            embed.set_thumbnail(url="attachment://image.jpg")
            channel = await self.collecting_embed
            await channel.edit(embed=embed)

       

