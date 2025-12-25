from typing import List, Optional, Dict
from models.user import User
from models.enums.methods import Methods
from configs import upload
users_dict : Dict[str, User]= {}

class UserData:
    async def get_user(self, username : str) -> Optional[User]:
        if users_dict.get(username):
            return users_dict.get(username)
        data = (await self.send_request(f"users/{username}",method=Methods.GET)).get("user")
        if data:
            user = User.parse_obj(data)
            users_dict[username] = user
            return user

    async def add_user(self, acc : User) -> Optional[User]:
        if await self.get_user(acc.username):return
        cdn_url = upload(acc.pfp)["secure_url"]
        acc.pfp=cdn_url
        data = (await self.send_request(f"users", data=acc.json(), method=Methods.POST)).get("user")
        if data:
            user = User.parse_obj(data)
            users_dict[acc.username] = user
            return user
    
    async def update_user(self, acc : User) -> Optional[User]:
        data = (await self.send_request(f"users", data=acc.json(), method=Methods.PUT)).get("user")
        if data:
            user = User.parse_obj(data)
            users_dict[acc.username] = user
            return user
