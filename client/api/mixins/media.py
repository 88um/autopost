import random
from interfaces.util import IGUtils as ig
from instagrapi.utils import dumps
from awaits.awaitable import awaitable


class Media:

    async def comment(self, media_id: str, text: str):
        data = {
            "user_breadcrumb": ig().gen_user_breadcrumb(len(text)),
            "inventory_source": "media_or_ad",
            "delivery_class": "organic",
            "idempotence_token": ig().generate_uuid(),
            "carousel_index": "1",
            "radio_type": "wifi-none",
            "_uid": self.user_id,
            "_uuid": self.uuid,
            "comment_text": text,
            "is_carousel_bumped_post": "true",
            "container_module": "comments_v2_feed_timeline",
            "feed_position": "0"
        }
        return await self.send_request('media/' + str(media_id) + '/comment/', data=ig().sign(dumps(data)))

    
    async def delete_media(self, media_id: str):
        data = {"media_id": int(media_id)}
        return await self.send_request(f"https://i.instagram.com/api/v1/media/{(media_id)}/delete/", data=data, with_signature=False)

    async def accept_collab(self, media_id : str, inviter_id : str):
        data = {"_uuid": self.uuid}
        url = f"https://i.instagram.com/api/v1/media/{media_id}_{inviter_id}_{self.user_id}/accept_coauthor_invite/"
        return await self.send_request(url,data=data, with_signature=False)

    async def expose(self):
        data = {"id": self.uuid, "experiment": "ig_android_profile_contextual_feed", "_uuid": self.uuid,
                "device_id": self.android_device_id, }
        await self.public_request(
            "https://i.instagram.com/api/v1/qe/expose/", data=ig().sign(dumps(data)))

    async def consent_handle(self):
        try:
            await self.send_request("https://i.instagram.com/api/v1/consent/existing_user_flow/", data=({"_uid": self.user_id,
                                                                                                         "_uuid": self.uuid, }))
        except:
            pass

        try:
            await self.send_request("https://i.instagram.com/api/v1/consent/existing_user_flow/", data=({"_uid": self.user_id,
                                                                                                        "_uuid": self.uuid,
                                                                                                         "current_screen_key": 'qp_intro',
                                                                                                         "updates": dumps({"existing_user_intro_state": "2"})}))
        except:
            pass

        try:
            await self.send_request("https://i.instagram.com/api/v1/consent/existing_user_flow/", data=({"_uid": self.user_id,
                                                                                                        "_uuid": self.uuid,
                                                                                                         "current_screen_key": 'tos_and_two_age_button',
                                                                                                         "updates": dumps({"age_consent_state": "2", "tos_data_policy_consent_state": "2"})}))
        except:
            pass
