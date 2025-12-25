from extractors import extract_media_v1
from typing import List, Tuple, Optional
from models.media import Media
from models.user import User
from utils import root
class Search:

    async def user_medias(self, user_id : int, cursor : str = "") -> Tuple[List[Media], Optional[str]]:
        if cursor is None: cursor = ""
        response = await self.send_request(f"feed/user/{user_id}/?max_id={cursor}")
        posts = [extract_media_v1(item) for item in response['items']]
        cursor = response.get("next_max_id")
        return posts, cursor
        
    async def user_info_v1(self, user_id: str):
        #CACHE THIS
        user = await root.get_user(username)
        if user:
            return user
        await self.send_request(f"users/{user_id}/info/")
        user_info = self.Json.get("user")
        username = user_info.get("username")
        id = user_info.get("pk")
        private = user_info.get("is_private")
        pfp = user_info.get("profile_pic_url")
        user = User(user_id=id, username=username, private=private, pfp=pfp)
        await root.add_user(user)
        return user

    async def user_info(self, username: str):
        #CACHE THIS
        user = await root.get_user(username)
        if user:
            return user

        await self.send_request(f"users/{username}/usernameinfo/")
        user_info = self.Json.get("user")
        username = user_info.get("username")
        id = user_info.get("pk")
        private = user_info.get("is_private")
        pfp = user_info.get("profile_pic_url")
        user = User(user_id=id, username=username, private=private, pfp=pfp)
        await root.add_user(user)
        return user
        