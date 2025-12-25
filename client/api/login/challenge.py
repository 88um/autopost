from interfaces.util import IGUtils
from utils import root
from models.user import User


class Challenge:
    async def options(self):
        self.mode = []
        MyPATH = self.Json['challenge']['api_path']
        self.url_api = 'https://i.instagram.com/api/v1' + MyPATH
        await self.send_request(self.url_api)
        self.mode = []
        if 'step_data' in self.Text:
            if ('phone_number') in self.Json['step_data']:
                ema = self.Json['step_data']['phone_number']
                self.mode.append('[0] Phone: {}'.format(ema))
            if ('email') in self.Json['step_data']:
                ema = self.Json['step_data']['email']
                self.mode.append('[1] Email: {}'.format(ema))
            if len(self.mode) > 0:
                return True
        # await self.r.close();
        return False

    async def send_code(self, myMode) -> bool:
        try:
            data = {'choice': myMode}
            await self.send_request(self.url_api, data=data)
            contact_point = self.Json.get("step_data").get("contact_point")
            return contact_point
        except Exception as e:
            print(self.Json)
            print(e)
            return False

    async def enter_code(self, myCode):
        try:
            # headers = {"User-Agent":"Instagram 203.0.0.29.118 Android (26/8.0.0; 480dpi; 1080x1920; Xiaomi; MI 5s; capricorn; qcom; en_US; 314665256)"}
            CodeData = {'security_code': myCode}
            if await self.send_request(self.url_api, data=CodeData,):
                if self.Text == '{"action":"close","status":"ok"}':
                    await self.login(self.twofac, True)
                else:
                    print(self.Text)
                    self.authorization_data = IGUtils().parse_authorization(
                        self.response.headers.get('ig-set-authorization'))
                    if not await root.get_user(self.username):
                        pfp = (self.Json['logged_in_user']['profile_pic_url'])
                        user = User(username=self.username,pfp=pfp,private=False,user_id=self.user_id)
                        await root.add_user(user)
                    self.logger.info(f"Logged in User: {self.username}")
                    await root.add_account(self)
                return True

        except Exception as e:
            print(e)
            return False
