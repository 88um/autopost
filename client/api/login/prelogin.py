import random
from instagrapi.utils import dumps
from interfaces.util import IGUtils as ig,awaitable

class Prelogin:
    async def get_tokens(self):
        data = {'device_id': self.android_device_id,'token_hash': '','custom_device_id': self.uuid,'fetch_reason': 'token_expired',}
        return await self.send_request('https://b.i.instagram.com/api/v1/zr/tokens/',data=data,login=True)

    async def trusted_friend(self):
        return await self.send_request('https://i.instagram.com/api/v1/trusted_friend/get_non_expired_requests_info/',login=True)

    async def mobile_launcher(self):
        data = {
        "bool_opt_policy":"0","mobileconfigsessionless":"",
        "api_version":"3","unit_type":"1",
        "query_hash":"ea255b967ef3c62a994f107aecddf892893cd12d291b748ccead62d0af9b921d",
        "device_id":self.uuid,"fetch_type":"ASYNC_FULL","family_device_id":self.phone_id}
        

        return await self.send_request('https://i.instagram.com/api/v1/launcher/mobileconfig/', data=ig().sign(dumps(data)),login=True)

    async def contact_point(self):
        data = {"phone_id":self.phone_id,"usage":"prefill"}
        return await self.send_request('https://i.instagram.com/api/v1/accounts/contact_point_prefill/', data=ig().sign(dumps(data)),login=True)

    async def pre_log(self):
        await self.get_tokens()
        await self.mobile_launcher()
        #await self.trusted_friend()
        return await self.contact_point()


class PostLogin:

    async def post_login(self):
        await self.get_tokens()
        await self.send_request("https://b.i.instagram.com/api/v1/multiple_accounts/get_account_family/")
        await self.register()
        await self.send_request("https://i.instagram.com/api/v1/loom/fetch_config/")
        await self.send_request("devices/ndx/api/async_get_ndx_ig_steps")
        await self.reels_tray()
        await self.get_timeline_feed()
        await self.badge()
        return await self.send_request("https://i.instagram.com/api/v1/direct_v2/get_presence/?suggested_followers_limit=100",login=True)

    async def register(self):
        data = {
            'device_type': 'android_fcm',
            'is_main_push_channel': 'false',
            'device_sub_type': '0',
            'device_token': 'd3L74WLgDvg:APA91bGLI7cSHtGeRVCsMlcQ2eamuv-DsYfNKctygMYXnX5M5LseKLhj5DYG1DLKtuLoiF6uG4E_2YMXUxA4W_1PX266wJnjYS_HEN_TSXScL1ZXA0E3bwjrJSP1G7y7CW6ajYJ1xZQS',
            'guid': self.uuid,
            '_uuid': self.uuid,
            'users': self.user_id,
            'family_device_id': self.phone_id,
        }
        await self.send_request('https://i.instagram.com/api/v1/push/register/', data=data,login=True)

    async def badge(self):
        data = {
            'phone_id': self.phone_id,
            'user_ids': self.user_id,
            'device_id': self.uuid,
            '_uuid': self.uuid,}

        await self.send_request('https://i.instagram.com/api/v1/notifications/badge/',data=data,login=True)

    async def reels_tray(self):
        data = {
            'supported_capabilities_new': '[{"name":"SUPPORTED_SDK_VERSIONS","value":"131.0,132.0,133.0,134.0,135.0,136.0,137.0,138.0,139.0,140.0,141.0,142.0,143.0,144.0,145.0,146.0,147.0,148.0,149.0,150.0,151.0,152.0,153.0,154.0,155.0,156.0,157.0,158.0"},{"name":"FACE_TRACKER_VERSION","value":"14"},{"name":"segmentation","value":"segmentation_enabled"},{"name":"COMPRESSION","value":"ETC2_COMPRESSION"},{"name":"world_tracker","value":"world_tracker_enabled"},{"name":"gyroscope","value":"gyroscope_enabled"}]',
            'reason': 'cold_start',
            'timezone_offset': '-18000',
            'tray_session_id': self.tray_session_id,
            'request_id': ig().generate_uuid(),
            '_uuid': self.uuid,
            'page_size': '50',
            'reel_tray_impressions': '{}',
        }
        return await self.send_request('https://i.instagram.com/api/v1/feed/reels_tray/', data=data,login=True)


