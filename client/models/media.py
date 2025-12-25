from .enums.post_types import PostTypes
from .enums.media_types import MediaTypes
from typing import Optional, List
from .basemodels import BaseModels
from .user import User

class Resource(BaseModels):
    video_url: Optional[str]  
    thumbnail_url: str
    media_type: MediaTypes


class Media(BaseModels):
    pk : int 
    caption : str
    like_count : int
    comment_count : int
    taken_at : float
    thumbnail_url : Optional[str]
    video_url : Optional[str]
    media_type : MediaTypes
    path : Optional[str]
    code : Optional[str]
    user : User
    resources : List[Resource] = []
    post_type: PostTypes = PostTypes.SCRAPED