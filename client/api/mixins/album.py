import time
from pathlib import Path
from typing import Dict, List
from urllib.parse import urlparse
from extractors import *
from instagrapi.utils import dumps


class Album:
    async def album_upload(
        self,
        paths: List[Path],
        caption: str,
        configure_timeout: int = 3,
        extra_data: Dict[str, str] = {},
    ) :
        
        children = []
        for path in paths:
            path = Path(path)
            if path.suffix.lower() in (".jpg", ".jpeg"):
                upload_id, width, height = await self.photo_rupload(path, to_album=True)
                children.append(
                    {
                        "upload_id": upload_id,
                        "edits": dumps(
                            {
                                "crop_original_size": [width, height],
                                "crop_center": [0.0, -0.0],
                                "crop_zoom": 1.0,
                            }
                        ),
                        "extra": dumps(
                            {"source_width": width, "source_height": height}
                        ),
                        "scene_capture_type": "",
                        "scene_type": None,
                    }
                )
            elif path.suffix.lower() == ".mp4":
                upload_id, width, height, duration, thumbnail = await self.video_rupload(
                    path, to_album=True
                )
                children.append(
                    {
                        "upload_id": upload_id,
                        "clips": dumps([{"length": duration, "source_type": "4"}]),
                        "extra": dumps(
                            {"source_width": width, "source_height": height}
                        ),
                        "length": duration,
                        "poster_frame_index": "0",
                        "filter_type": "0",
                        "video_result": "",
                        "date_time_original": time.strftime("%Y%m%dT%H%M%S.000Z",(time.localtime())),
                        "audio_muted": "false",
                    }
                )
                await self.photo_rupload(thumbnail, upload_id)
            

        for attempt in range(50):
            self.logger.debug(f"Attempt #{attempt} to configure Album: {paths}")
            time.sleep(configure_timeout)
            try:
                configured = await self.album_configure(
                    children, caption,  extra_data=extra_data
                )
            except Exception as e:
                if "Transcode not finished yet" in str(e):
                    """
                    Response 202 status:
                    {"message": "Transcode not finished yet.", "status": "fail"}
                    """
                    time.sleep(configure_timeout)
                    continue
                raise e
            else:
                if configured:
                    media = configured.get("media")
                    await self.expose()
                    return extract_media_v1(media)
        

    async def album_configure(
        self,
        childs: List,
        caption: str,
        extra_data: Dict[str, str] = {},
    ) -> Dict:
        upload_id = str(int(time.time() * 1000))
        data = {
            "timezone_offset": str("-14000"),
            "source_type": "4",
            "creation_logger_session_id": self.client_session_id,
            "caption": caption,
            "client_sidecar_id": upload_id,
            "upload_id": upload_id,
            # "location": self.build_location(name, lat, lng, address),
            "suggested_venue_position": -1,
            "device": self.device,
            "is_suggested_venue": False,
            "children_metadata": [
                {
                    "source_type": "4",
                    "timezone_offset": str("-14000"),
                    "device": dumps(self.device),
                    **child,
                }
                for child in childs
            ],
            **extra_data
        }
        return await self.send_request(
            "media/configure_sidecar/", self.with_default_data(data)
        )
