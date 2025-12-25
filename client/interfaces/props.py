import requests, io
from utils import root, pfps
from configs import bot
class Props():

    @property
    async def channel(self):
        return bot.get_channel(int((await self.customer).channel_id))


    @property
    async def customer(self):
        customer = await root.get_customer(self.owner)
        return customer
    
    @property
    async def pfp(self):
        if pfps.get(self.username):
            return io.BytesIO(pfps.get(self.username))
        else:
            user = await root.get_user(self.username)
            if user:
                content = requests.get(user.pfp).content
                my_pfp =io.BytesIO(content)
                pfps[self.username]=content
                return my_pfp
            else:
                return io.BytesIO(requests.get("https://www.google.com/url?sa=i&url=https%3A%2F%2Fcommons.wikimedia.org%2Fwiki%2FFile%3ADefault_pfp.jpg&psig=AOvVaw0UtK0RjGnNXl7Kvsjncm_B&ust=1686505189491000&source=images&cd=vfe&ved=0CBAQjRxqFwoTCODSocefuf8CFQAAAAAdAAAAABAE").content)

    @property
    async def logs(self):
        return await root.get_logs(self.username)

    @property
    def is_deleting(self) -> bool:
        return self.state.delete_state is not None

    @property
    def is_collecting(self) -> bool:
        return self.state.collect_state is not None

    @property
    def is_posting(self) -> bool:
        return self.state.posting_state is not None