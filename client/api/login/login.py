from interfaces.util import IGUtils
from .challenge import Challenge
from .setup import Setup
from .private import Private
from .prelogin import Prelogin
import time
import random
import time
import uuid
from models.user import User
from utils import root
from instagrapi.utils import dumps
from exceptions import TwoFacRequired
from api.mixins.search import Search


class Login(Challenge, Setup, Private, Prelogin, Search):
    twofac : str = None

    @property
    def headers(self) -> dict:
        headers = {
            "X-IG-App-Locale": 'en_US',
            "X-IG-Device-Locale": 'en_US',
            "X-IG-Mapped-Locale": 'en_US',
            "X-Pigeon-Session-Id": IGUtils().generate_uuid('UFS-', '-1'),
            "X-Pigeon-Rawclienttime": str(round(time.time(), 3)),
            "X-IG-Bandwidth-Speed-KBPS": str(random.randint(2500000, 3000000) / 1000),
            "X-IG-Bandwidth-TotalBytes-B": str(random.randint(5000000, 90000000)),
            "X-IG-Bandwidth-TotalTime-MS": str(random.randint(2000, 9000)),
            "X-IG-App-Startup-Country":  'US',
            "X-Bloks-Version-Id": self.bloks_versioning_id,
            "X-IG-WWW-Claim": "0",
            "X-Bloks-Is-Layout-RTL": "false",
            "X-Bloks-Is-Panorama-Enabled": "true",
            "X-IG-Device-ID": self.uuid,
            "X-IG-Family-Device-ID": self.phone_id,
            "X-IG-Android-ID": self.android_device_id,
            "X-IG-Timezone-Offset": '-14400',
            "X-IG-Connection-Type": "WIFI",
            "X-IG-Capabilities": "3brTvx0=",
            "X-IG-App-ID": "567067343352427",
            "Priority": "u=3",
            "User-Agent": self.user_agent,
            "Accept-Language":  'en-US',
            "X-MID": str(self.mid),
            "Accept-Encoding": "gzip, deflate",
            "Host": 'i.instagram.com',
            "X-FB-HTTP-Engine": "Liger",
            "Connection": "keep-alive",
            'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
            "X-FB-Client-IP": "True",
            "X-FB-Server-Cluster": "True",
            "IG-INTENDED-USER-ID": str(0),
            "X-IG-Nav-Chain": "9MV:self_profile:2,ProfileMediaTabFragment:self_profile:3,9Xf:self_following:4",
            "X-IG-SALT-IDS": str(random.randint(1061162222, 1061262222)),
        }
        if self.user_id:
            next_year = time.time() + 31536000
            headers.update({"Authorization": self.authorization})
            headers.update({"IG-INTENDED-USER-ID": str(self.user_id), "IG-U-DS-USER-ID": str(self.user_id), "IG-U-IG-DIRECT-REGION-HINT": f"LLA,{self.user_id},{next_year}:01f7bae7d8b131877d8e0ae1493252280d72f6d0d554447cb1dc9049b6b2c507c08605b7", "IG-U-SHBID": f"12695,{self.user_id},{next_year}:01f778d9c9f7546cf3722578fbf9b85143cd6e5132723e5c93f40f55ca0459c8ef8a0d9f",
                           "IG-U-SHBTS": f"{int(time.time())},{self.user_id},{next_year}:01f7ace11925d0388080078d0282b75b8059844855da27e23c90a362270fddfb3fae7e28", "IG-U-RUR": f"RVA,{self.user_id},{next_year}:01f7f627f9ae4ce2874b2e04463efdb184340968b1b006fa88cb4cc69a942a04201e544c", })
        if self.rur:
            headers.update({"IG-U-RUR": self.rur})
        if self.claim:
            headers.update({"X-IG-WWW-Claim": self.claim})
        return headers

    
    async def login_by_sessionid(self, session: str):
        self.set_credentials()
        user_id = session.split("%")[0]
        self.authorization_data = {
            "ds_user_id": session.split("%")[0], 
            "sessionid": session
            }
        user = await self.user_info_v1(user_id)
        self.my_pfp = user.pfp
        self.username = user.username
        

    
    async def login(self, twofac=None, relogin: bool = False):
        self.set_credentials()
        self.twofac = twofac
        try:
                await self.pre_log()
        except:
            pass
        data = {"jazoest": IGUtils().generate_jazoest(self.phone_id), "country_codes": "[{\"country_code\":\"%d\",\"source\":[\"default\"]}]" % int(1), "phone_id": self.phone_id, "enc_password": await IGUtils().password_encrypt(self.password), "username": self.username, "adid": self.advertising_id, "guid": self.uuid, "device_id": self.android_device_id, "google_tokens": "[]", "login_attempt_count": "0"}
        try:
            await self.send_request('https://i.instagram.com/api/v1/accounts/login/', data=IGUtils().sign(dumps(data)), proxiez=True, login=True)
        except TwoFacRequired:
            if twofac:
                self.logger.info(f"2fac code {twofac} for User: {self.username}")
                two_factor_identifier = self.Json.get(
                    'two_factor_info', {}).get('two_factor_identifier')
                data = {"verification_code": twofac, "phone_id": self.phone_id, "_csrftoken": self.token, "two_factor_identifier": two_factor_identifier, "username": self.username,
                        "trust_this_device": "0", "guid": self.uuid, "device_id": self.android_device_id, "waterfall_id": str(uuid.uuid4()), "verification_method": "3"}
                await self.send_request('https://i.instagram.com/api/v1/accounts/two_factor_login/', data=IGUtils().sign(dumps(data)), proxiez=True, login=True)
            else:
                raise TwoFacRequired
        self.authorization_data = IGUtils().parse_authorization(
            self.response.headers.get('ig-set-authorization'))
        if not await root.get_user(self.username):
            pfp = (self.Json['logged_in_user']['profile_pic_url'])
            user = User(username=self.username,pfp=pfp,private=False,user_id=self.user_id)
            await root.add_user(user)
        self.logger.info(f"Logged in User: {self.username}")
        self.credentials = self.get_settings()
        if not relogin:await root.add_account(self)
        return True

   
