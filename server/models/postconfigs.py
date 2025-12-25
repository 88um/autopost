from .basemodels import BaseModels
from typing import List
from .enums.media_types import MediaTypes
from .target import Target

class PostConfigs(BaseModels):
    reels_mode: bool = True
    use_tags: bool = True
    repost_caption: bool = False
    auto_refill: bool = False
    auto_refill_number: int = 10
    auto_refill_likes : int = 1000
    auto_refill_comments : int = 1
    auto_refill_targets: List[Target] = []
    hashtags: List[str] = ["#like"]
    captions: List[str] = ["Like and comment!"]
    types: List[MediaTypes] = [MediaTypes.ALBUM, MediaTypes.PIC, MediaTypes.REEL]
    delay: int = 3600
