import json
import random
import time
from pathlib import Path
from typing import Dict, List
from urllib.parse import urlparse
from uuid import uuid4
from extractors import *


try:
    from PIL import Image
except ImportError:
    raise Exception("You don't have PIL installed. Please install PIL or Pillow>=8.1.1")


class Photo:
   

    async def photo_rupload(
        self, path: Path, upload_id: str = "", to_album: bool = False
    ) -> tuple:

        assert isinstance(path, Path), f"Path must been Path, now {path} ({type(path)})"
        # upload_id = 516057248854759
        upload_id = upload_id or str(int(time.time() * 1000))
        assert path, "Not specified path to photo"
        waterfall_id = str(uuid4())
        # upload_name example: '1576102477530_0_7823256191'
        upload_name = "{upload_id}_0_{rand}".format(
            upload_id=upload_id, rand=random.randint(1000000000, 9999999999)
        )
        # media_type: "2" when from video/igtv/album thumbnail, "1" - upload photo only
        rupload_params = {
            "retry_context": '{"num_step_auto_retry":0,"num_reupload":0,"num_step_manual_retry":0}',
            "media_type": "1",  # "2" if upload_id else "1",
            "xsharing_user_ids": "[]",
            "upload_id": upload_id,
            "image_compression": json.dumps(
                {"lib_name": "moz", "lib_version": "3.1.m", "quality": "80"}
            ),
        }
        if to_album:
            rupload_params["is_sidecar"] = "1"
        with open(path, "rb") as fp:
            photo_data = fp.read()
            photo_len = str(len(photo_data))
        headers = {
            "Accept-Encoding": "gzip",
            "X-Instagram-Rupload-Params": json.dumps(rupload_params),
            "X_FB_PHOTO_WATERFALL_ID": waterfall_id,
            "X-Entity-Type": "image/jpeg",
            "Offset": "0",
            "X-Entity-Name": upload_name,
            "X-Entity-Length": photo_len,
            "Content-Type": "application/octet-stream",
            "Content-Length": photo_len,
        }
        response = await self.public_request(
            "https://{domain}/rupload_igphoto/{name}".format(
                domain='i.instagram.com', name=upload_name
            ),
            data=photo_data,
            headers=headers,
        )
        with Image.open(path) as im:
            width, height = im.size
        return upload_id, width, height

    async def photo_upload(
        self,
        path: Path,
        caption: str,
        upload_id: str = "",
        extra_data: Dict[str, str] = {},
    ): 
        path = Path(path)
        upload_id, width, height = await self.photo_rupload(path, upload_id)
        for attempt in range(10):
            self.logger.debug(f"Attempt #{attempt} to configure Photo: {path}")
            time.sleep(3)
            if await self.photo_configure(
                upload_id, width, height, caption, 
                extra_data=extra_data
            ):
                media = self.Json.get("media")
                await self.expose()
                return extract_media_v1(media)
       

    async def photo_configure(
        self,
        upload_id: str,
        width: int,
        height: int,
        caption: str,
        extra_data: Dict[str, str] = {},
    ) -> Dict:
       
        data = {
            "timezone_offset": "-14000",
            "camera_model": self.device.get("model", ""),
            "camera_make": self.device.get("manufacturer", ""),
            "scene_type": "?",
            "nav_chain": "8rL:self_profile:4,ProfileMediaTabFragment:self_profile:5,UniversalCreationMenuFragment:universal_creation_menu:7,ProfileMediaTabFragment:self_profile:8,MediaCaptureFragment:tabbed_gallery_camera:9,Dd3:photo_filter:10,FollowersShareFragment:metadata_followers_share:11",
            "date_time_original": time.strftime("%Y%m%dT%H%M%S.000Z",(time.localtime())),
            "date_time_digitalized": time.strftime("%Y%m%dT%H%M%S.000Z",(time.localtime())),
            "creation_logger_session_id": self.client_session_id,
            "scene_capture_type": "standard",
            "multi_sharing": "1",
            "media_folder": "Camera",
            "source_type": "4",
            "caption": caption,
            "upload_id": upload_id,
            "device": self.device,
            "edits": {
                "crop_original_size": [width * 1.0, height * 1.0],
                "crop_center": [0.0, 0.0],
                "crop_zoom": 1.0,
            },
            "extra": {"source_width": width, "source_height": height},
            **extra_data
        }
        return await self.send_request("media/configure/", self.with_default_data(data))

    