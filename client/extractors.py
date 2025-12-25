from copy import deepcopy
from models.media import Media, Resource
from models.user import User
from models.enums.media_types import MediaTypes


def extract_resource_v1(data):
    if "video_versions" in data:
        data["video_url"] = sorted(
            data["video_versions"], key=lambda o: o["height"] * o["width"]
        )[-1]["url"]
    data["thumbnail_url"] = sorted(
        data["image_versions2"]["candidates"],
        key=lambda o: o["height"] * o["width"],
    )[-1]["url"]
    data["media_type"] = MediaTypes.get(data["media_type"])
    return Resource(**data)

def extract_media_v1(data):
    media = deepcopy(data)
    media_type = MediaTypes.get(media["media_type"])
    media["media_type"] = media_type

    if media_type == MediaTypes.REEL:
        media["video_url"] = sorted(
            media["video_versions"], key=lambda o: o["height"] * o["width"]
        )[-1]["url"]
        if "image_versions2" in media:
            media["thumbnail_url"] = sorted(
                media["image_versions2"]["candidates"],
                key=lambda o: o["height"] * o["width"],
            )[-1]["url"]

    if media_type == MediaTypes.PIC:
            media["thumbnail_url"] = sorted(
                media["image_versions2"]["candidates"],
                key=lambda o: o["height"] * o["width"],
            )[-1]["url"]

    if media["media_type"] == MediaTypes.ALBUM:
        media.pop("thumbnail_url", "")
        media.pop("video_url", "")
    
    user = User(user_id=media["user"]["pk_id"], username=media["user"]["username"], pfp=media['user']["profile_pic_url"],private=media['user']["is_private"])
    media["like_count"] = media.get("like_count", 0)
    media["comment_count"] = media.get("comment_count", 0)
    media['caption'] = (media.get("caption") or {}).get("text", "")
    media["user"] = user
    return Media(
        resources=[
            extract_resource_v1(edge) for edge in media.get("carousel_media", [])
        ],
        **media,
    )
