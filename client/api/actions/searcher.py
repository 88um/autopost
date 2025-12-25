import time
import asyncio
import random
from api.mixins.search import Search
from models.media import Media
from typing import List
from models.state import CollectingState
from models.enums.collecting_types import CollectingStateTypes
from exceptions import *
from utils import root
class Searcher(Search):

    async def convert(self, username : str):
        user = await self.user_info(username)
        return user.user_id

    async def searching_state(self, new_state : CollectingState) -> List[Media]:
        if new_state.type == CollectingStateTypes.DELETING:
            return await self.get_my_media(new_state)
        return await self.get_posts(new_state)

    async def refill_media(self):
        if len(self.posts)> 0:return
        while self.state.collect_state is not None:
            await asyncio.sleep(5)
        index = 0
        targets = self.configs.auto_refill_targets.copy()
        while len(self.posts) <  self.configs.auto_refill_number and index < len(targets) and targets and self.state.posting_state:
            if self.paused:
                await asyncio.sleep(5)
                continue
            target = targets[index]
            try:
                new_state = CollectingState(type=CollectingStateTypes.POSTING, 
                posts_number=(self.configs.auto_refill_number - len(self.posts)),
                likes_number=target.likes,
                comments_number=target.comments,
                target_user=target.user
                )
                await self.get_posts(new_state)
            except PrivateUser:
                self.configs.auto_refill_targets.remove(target)
            finally:
                index+=1
                await root.update_account(self)
        

    async def get_my_media(self, new_state : CollectingState) -> List[Media]:
        while self.state.collect_state is not None:
            await asyncio.sleep(5)
        self.state.collect_state = new_state
        await self.ctx.send_collecting_embed(self)
        cursor = True
        while cursor and len(new_state.posts) < new_state.posts_number and self.state.collect_state:
            if self.paused:
                await asyncio.sleep(5)
                continue
            if cursor is not True:

                print(f"[RUNNING] Collected {len(new_state.posts)} posts for {self.username} so far...")
                await asyncio.sleep(random.uniform(5.5, 9.8))

            posts, new_state.cursor = await self.user_medias(self.user_id, new_state.cursor)
            new_state.posts.extend(posts)
            new_state.posts = [post for post in new_state.posts if ((round(float(time.time() - post.taken_at)/3600) >= new_state.age) and post.like_count <= new_state.likes_number and post.comment_count <=new_state.comments_number)]
            cursor = new_state.cursor
            new_state.posts[:new_state.posts_number]
            try:await self.ctx.send_collecting_embed(self)
            except:pass
            await root.update_account(self)
        good_posts = new_state.posts[:new_state.posts_number]
        self.state.collect_state = None
        await root.update_account(self)
        return good_posts   

    
    
    async def get_posts(self, new_state : CollectingState) -> List[Media]:
        while self.state.collect_state is not None:
            await asyncio.sleep(5)
        logs = await self.logs
        self.state.collect_state = new_state
        await self.ctx.send_collecting_embed(self)
        new_state.target_id = new_state.target_id or await self.convert(new_state.target_user)
        cursor = True
        while cursor and len(new_state.posts) < new_state.posts_number and self.state.collect_state:
            if self.paused:
                await asyncio.sleep(5)
                continue
            if cursor is not True:
                print(f"[RUNNING] Collected {len(new_state.posts)} posts for {self.username} so far...")
                await asyncio.sleep(random.uniform(5.5, 9.8))

            posts, new_state.cursor = await self.user_medias(new_state.target_id, new_state.cursor)
            new_state.posts.extend(posts)
            new_state.posts = [post for post in new_state.posts if post.comment_count >=new_state.comments_number and post.like_count >= new_state.likes_number and str(post.pk) not in logs and post.media_type in self.configs.types and post.pk not in [post.pk for post in self.posts]]
            new_state.posts[:new_state.posts_number]
            cursor = new_state.cursor
            try:await self.ctx.send_collecting_embed(self)
            except:pass
            await root.update_account(self)
        good_posts = new_state.posts[:new_state.posts_number]
        self.state.collect_state = None
        self.posts.extend(good_posts)
        await root.update_account(self)
        return good_posts


    
