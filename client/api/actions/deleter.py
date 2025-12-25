import asyncio
import random
from models.state import DeleteState
from models.state import CollectingState
from utils import root
from api.mixins.media import Media
class Deleter(Media):

    async def delete_state(self, new_state : CollectingState):
        posts = await self.searching_state(new_state)
        new_state = DeleteState(**new_state.dict())
        new_state.posts=posts
        await self.delete_posts(new_state)

    async def delete_posts(self, new_state: DeleteState):
        self.state.delete_state = new_state
        while self.state.delete_state:
            if self.paused:
                await asyncio.sleep(5)
                continue
            if len(new_state.posts) == 0:
                break
            post = random.choice(new_state.posts)
            try:
                await self.delete_media(post.pk)
                new_state.done += 1
                print(f"[DELETING] | User: {self.username} | Done: {new_state.done} | Error: {new_state.error} | Posts Left: {len(new_state.posts)-1}")
            except Exception as e:
                print(e)
                new_state.error += 1
                print(f"[DELETING] | User: {self.username} | Done: {new_state.done} | Error: {new_state.error} | Posts Left: {len(new_state.posts)-1}")
            finally:
                new_state.posts.remove(post)
                await root.update_account(self)
                try:await self.ctx.send_deleting_embed(self)
                except:pass
                await asyncio.sleep(new_state.delay)
        self.state.delete_state = None
        await (await self.channel).send(f"{new_state.done}x posts for {self.username} have been deleted")
