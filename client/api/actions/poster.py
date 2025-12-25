import aiohttp
import time
import random
import traceback
import asyncio
import requests
from discord import File
from typing import List
from api.mixins.album import Album
from api.mixins.clip import Clip
from api.mixins.photo import Photo
from api.mixins.video import Video
from models.media import Media
from models.logmodel import Log
from models.enums.media_types import MediaTypes
from models.enums.post_types import PostTypes
from models.state import PostingState
from extractors import *
from utils import *
from exceptions import *
from configs import cloudinary, destroy
from awaits.awaitable import awaitable



class Poster(Album, Clip, Photo, Video):
    collab_acc = None

    def delete_urls(self, post : Media):
        try:
            public_id = cloudinary.utils.cloudinary_url(post.thumbnail_url)[0]['public_id']
            destroy(public_id)
            if post.video_url:
                public_id = cloudinary.utils.cloudinary_url(post.video_url)[0]['public_id']
                destroy(public_id)
        except:pass

    async def countdown(self):
        original = self.configs.delay
        delay = self.configs.delay
        while delay > 0:
            print(f"Countdown: {delay} seconds")
            await asyncio.sleep(1)
            delay -= 1
            if original!=self.configs.delay:
                delay = self.configs.delay
        print("Countdown complete!")

    async def posting_state(self, new_state : PostingState):
        error = None
        self.state.posting_state = new_state
        customer = await self.customer
        channel = (await self.channel)
        await self.ctx.send_posting_embed(self)
        while self.state.posting_state and running.get(self.username):
            try:
                if self.paused:
                    await asyncio.sleep(5)
                    continue
                if len(self.posts) == 0:
                    await (await self.channel).send(f"[!] All posts for {self.username} have been posted!")
                    break
                if customer.is_expired():
                    raise SubExpired
                post = self.posts[0]
                await self.post(post)
                self.posts.remove(post)
                await root.add_log(Log(username=self.username, log=str(post.pk)))
                await root.update_account(self)
                new_state.done+=1
                try:await self.ctx.send_posting_embed(self)
                except:pass
                print(f"\n[POSTING] | User : {self.username} | Done: {new_state.done} | Error : {new_state.error} | Posts Left {len(self.posts)}\n")
                await asyncio.sleep(random.uniform(self.configs.delay, self.configs.delay+300))
                if self.configs.auto_refill:await self.refill_media()
            except (FileNotFoundError,MediaWriteFail,InvalidAspectRatio):
                error+=1
                self.posts.remove(post)
                await root.add_log(Log(username=self.username, log=str(post.pk)))
                await root.update_account(self)
            except (ActionBlocked, RateLimited):
                await (await self.channel).send(f"{self.username} is action blocked from posting/collecting posts. I will wait 3 hours before continuing.")
                await asyncio.sleep(3600*3)
            except Striked:
                no = True
                def check(msg):return str(msg.author.id) == str(self.owner) and msg.channel == channel
                await (await self.channel).send(f"{self.username} is strike locked. Press 'Y' after appealing the strike to continue or press 'N' to stop posting.")
                while no:
                    msg = await bot.wait_for("message", check=check);com = msg.content.lower()
                    if com=='y':
                        no=False
                        await (await self.channel).send(f"Resuming posts for {self.username}")
                    else:
                        self.state.posting_state = None
                        await (await self.channel).send(f"Stopping posts for {self.username}")
                        no=False
            except (ChallengeCodeRequired,ChallengeLocked) as e:
                def check(msg):return str(msg.author.id) == str(self.owner) and msg.channel == channel
                async for msg in (await self.channel).history(limit=10):
                    if str(msg.author.id) == str(self.owner):
                        await msg.reply(f"**{self.username}** has been challenge locked. Complete the challenge then type Y to resume comments. (Type 'Stop' to cancel)")
                        break
                while True:
                    msg = await bot.wait_for("message", check=check)
                    answer = msg.content.lower()
                    if answer == 'y':
                        await msg.reply(f"Resuming posting for {self.username}!")
                        break
                    elif answer == "stop"or answer=="n":
                        self.state.posting_state = None
                        await handle_posting_exceptions(self, e)
                        break
            except NotLoggedIn as e:
                if self.relogin:
                    self.clear_credentials()
                    try:await self.login(relogin=True)
                    except Exception as e:
                        self.state.posting_state = None
                        await handle_posting_exceptions(self, e)
                else:
                    self.state.posting_state = None
                    await handle_posting_exceptions(self, e)
            except (MethodNotAllowed,CollabFail):
                await (await self.channel).send(f"[!] Unable to accept collab posts. Please restart after checking on both your posting and accepting accounts.")
                break
            except ConsentRequired:
                await self.consent_handle()

        self.state.posting_state = None


    @awaitable
    def write_content(self, url : str):
        response = requests.get(url)
        if response.status_code==200:
            content_type = response.headers.get('content-type')
            file_extension = '.mp4' if 'video' in content_type else '.jpeg'
            file_path = f'media/{self.username}_{time.time()}{file_extension}'

            with open(file_path, 'wb') as file:
                file.write(response.content)
            return file_path
        else:
            raise MediaWriteFail 

    async def reping(self, post: Media) -> Media:
        response = await self.public_request(f"media/{post.pk}/info/")
        item = response["items"][0]
        post = extract_media_v1(item)
        return post

    async def get_slides(self, post: Media) -> List[str]:
        files = []
        check = post.resources[0].video_url or post.resources[0].thumbnail_url
        if not await check_media_url(check):
            post = await self.reping(post.pk)
        for resourse in post.resources:
            url = resourse.video_url or resourse.thumbnail_url
            slide = await self.write_content(url)
            files.append(slide)
        return files

    async def upload(self, post: Media, extra_data: dict = {}) -> Media:
        files = []
        try:
            if post.media_type == MediaTypes.ALBUM:
                files.extend(await self.get_slides(post))
                response = await self.album_upload(files, post.caption, extra_data=extra_data)

            elif post.media_type == MediaTypes.PIC:
                if not await check_media_url(post.thumbnail_url):
                    print("Repinging")
                    post = await self.reping(post.pk)
                photo = await self.write_content(post.thumbnail_url)
                files.append(photo)
                if self.configs.reels_mode:
                    video = pic_to_vid(photo)
                    files.append(video)
                    response = await self.clip_upload(video, post.caption, photo, extra_data=extra_data)
                else:
                    response = await self.photo_upload(photo, post.caption, extra_data=extra_data)

            else:
                if not await check_media_url(post.thumbnail_url):
                    post = await self.reping(post.pk)
                thumbnail = await self.write_content(post.thumbnail_url)
                video = await self.write_content(post.video_url)
                files.extend([thumbnail, video])
                response = await self.clip_upload(video, post.caption, thumbnail, extra_data=extra_data)

            if self.configs.use_tags and self.configs.hashtags:
                tags = random.choice(self.configs.hashtags)
                try:
                    await self.comment(response.pk, tags)
                except ActionBlocked:
                    pass

            delete_files(files)
            return response
        except Exception as e:
            delete_files(files)
            raise e

    async def manual_upload(self, post: Media, extra_data: dict = {}) -> Media:
        files = []
        try:

            if post.media_type == MediaTypes.PIC:
                photo = await self.write_content(post.thumbnail_url)
                files.append(photo)
                response = await self.photo_upload(photo, post.caption, extra_data=extra_data)

            else:
                thumbnail = await self.write_content(post.thumbnail_url) if post.thumbnail_url else None
                video = await self.write_content(post.video_url)
                files.extend([thumbnail, video])
                response = await self.clip_upload(video, post.caption, thumbnail, extra_data=extra_data)

            if self.configs.use_tags and len(self.configs.hashtags) > 0:
                tags = random.choice(self.configs.hashtags)
                try:
                    await self.comment(response.pk, tags)
                except ActionBlocked:
                    pass

            delete_files(files)
            self.delete_urls(post)
            return response
        except Exception as e:
            delete_files(files)
            raise e

    async def post(self, post: Media) -> Media:

        if not self.configs.repost_caption and self.configs.captions and post.post_type==PostTypes.SCRAPED:
            post.caption = random.choice(self.configs.captions)

        if self.collab_id:
            extra_data = {"invite_coauthor_user_id": self.collab_id}
        else:
            extra_data = {}

        if post.post_type == PostTypes.SAVED:
            result = await self.manual_upload(post)

        else:
            result = await self.upload(post, extra_data)

        if self.collab_acc:
            await self.collab_acc.accept_collab(result.pk, self.user_id)

        return result


    async def create_discord_files(self, file_paths : List[str]) -> List[File]:
        discord_files = []
        for path in file_paths:
            with open(path, "rb") as file:
                discord_file = File(file)
                discord_files.append(discord_file)
            try:os.remove(path)
            except:pass
        return discord_files

    
    async def show(self, post: Media) -> List[File]:
        files = []
        if post.media_type == MediaTypes.ALBUM:
            files.extend(await self.get_slides(post))
        elif post.media_type == MediaTypes.PIC:
            files.append(await self.write_content(post.thumbnail_url))
        else:
            files.append(await self.write_content(post.video_url))
        
        return await self.create_discord_files(files)

