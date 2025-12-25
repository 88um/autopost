import pytz, discord
from .basemodels import BaseModels
from .enums.collecting_types import CollectingStateTypes
from typing import Optional
from discord import Embed
from datetime import datetime



class Context(BaseModels):
    channel_id : Optional[str] 
    client_last_message_id : Optional[str] 
    posting_embed_id : Optional[str] 
    deleting_embed_id : Optional[str] 
    collecting_embed_id : Optional[str] 
    display_name : str
    avatar_url : str

    
