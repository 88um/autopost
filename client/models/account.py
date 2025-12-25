from datetime import datetime
from typing import List, Dict, Optional
from .context import Context
from .media import Media
from .basemodels import BaseModels
from .state import State
from .postconfigs import PostConfigs



class Account(BaseModels):
    username : str
    password : str
    owner : str
    ctx : Context 
    collab_id : int = None
    collab_acc : Optional["Account"] = None
    paused : bool = False
    relogin : bool = False
    posts : List[Media] = []
    state : State = State()
    configs : PostConfigs = PostConfigs()
    credentials : Dict = {} 
    created_at : datetime = datetime.now()


class AccountWrapper(BaseModels):
    username : str
    password : str
    owner : str
    ctx : Context 
    collab_id : int = None
    collab_acc : Optional["AccountWrapper"] = None
    paused : bool = False
    relogin : bool = False
    posts : List[Media] = []
    state : State = State()
    configs : PostConfigs = PostConfigs()
    credentials : Dict = {} 



