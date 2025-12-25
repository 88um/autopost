import json, hashlib, random, base64
from instagrapi.utils import dumps, gen_token
from interfaces.util import IGUtils
from models.basemodels import BaseModels
class Setup:

    @property
    def device(self) -> dict:
        return {
            key: val
            for key, val in self.device_settings.items()
            if key in ["manufacturer", "model", "android_version", "android_release"]
        }

    @property
    def authorization(self) -> str:
        if hasattr(self, "authorization_data"):
            b64part = base64.b64encode(dumps(self.authorization_data).encode()).decode()
            return f'Bearer IGT:2:{b64part}'
        return ''
    
    @property
    def user_id(self) -> str :
        if hasattr(self, "authorization_data"):
            return self.authorization_data.get("ds_user_id")
        return None
    
    @property
    def session_id(self) -> str:
        if hasattr(self, "authorization_data"):
            return self.authorization_data.get("sessionid")
        return None

    @property
    def token(self) -> str:
        if not getattr(self, "_token", None):
            self._token = self.credentials.get("csrftoken", gen_token(64))
        return self._token

    @property
    def user_agent(self):
        return "Instagram 241.1.0.18.114 Android (31/12; 420dpi; 1080x2186; samsung; SM-A525M; a52q; qcom; pt_BR; 379517355)"


    @property 
    def device_settings(self):
        try:
            settings={}
            useragent = self.user_agent 
            settings['app_version'] = useragent.split("Instagram ")[1].split(" ")[0]   
            settings['android_version'] = int(useragent.split("Android ")[1].split("/")[0].replace("(",""))      
            settings['android_release'] = useragent.split("Android ")[1].split("/")[1].split(";")[0]  
            settings['dpi'] = (useragent.split(";")[1])[1:]
            settings['resolution'] = useragent.split(";")[2][1:]
            settings['manufacturer'] = useragent.split(";")[3][1:]
            settings['device'] = useragent.split(";")[5][1:]
            settings['model'] = useragent.split(";")[4][1:]
            settings['cpu'] = useragent.split(";")[6][1:]
            settings['version_code'] = useragent.split(";")[8].replace(")","")[1:]
            return settings
        except:
            return { "app_version": "203.0.0.29.118", "android_version": 26, "android_release": "8.0.0", "dpi": "480dpi", "resolution": "1080x1920", "manufacturer": "Xiaomi", "device": "capricorn", "model": "MI 5s", "cpu": "qcom", "version_code": "314665256", }


    @property
    def bloks_versioning_id(self):
        return hashlib.sha256(json.dumps(self.device_settings).encode()).hexdigest()
    
    def get_settings(self) -> dict:
        return { "uuids": { "phone_id": self.phone_id, "uuid": self.uuid, "client_session_id": self.client_session_id, "advertising_id": self.advertising_id, "android_device_id": self.android_device_id, "request_id": self.request_id, "tray_session_id": self.tray_session_id, }, "mid": self.mid, "ig_u_rur": self.rur, "ig_www_claim": self.claim, "authorization_data": self.authorization_data,   "device_settings": self.device_settings, "user_agent": self.user_agent }

    def with_extra_data(self, data : dict):
        return self.with_default_data({
            "phone_id": self.phone_id,
            "_uid": str(self.user_id),
            "guid": self.uuid,
            **data
        })

    
    def with_default_data(self, data : dict):
        return {
            "_uuid":self.uuid,
            "device_id":self.android_device_id,
            **data
        }

    def set_credentials(self):
        self.authorization_data = self.credentials.get('authorization_data', {})
        self.set_uuids(self.credentials.get("uuids", {}))
        self.rur = self.credentials.get("ig_u_rur")
        self.claim = self.credentials.get("ig_www_claim")
        self.mid = self.credentials.get("mid")
        self.credentials = self.get_settings()
        return self.credentials

    def clear_credentials(self):
        self.credentials={}
        self.credentials= self.set_credentials()


    
    def set_uuids(self, uuids: dict = None):
        self.phone_id = uuids.get("phone_id", IGUtils().generate_uuid())
        self.uuid = uuids.get("uuid", IGUtils().generate_uuid())
        self.client_session_id = uuids.get("client_session_id", IGUtils().generate_uuid())
        self.advertising_id = uuids.get("advertising_id", IGUtils().generate_uuid())
        self.android_device_id = uuids.get("android_device_id", IGUtils().generate_android_device_id())
        self.request_id = uuids.get("request_id", IGUtils().generate_uuid())
        self.tray_session_id = uuids.get("tray_session_id", IGUtils().generate_uuid())
        self.credentials["uuids"] = uuids
