import json
from api.actions.searcher import Searcher
from api.actions.deleter import Deleter
from api.login.login import Login
from api.actions.poster import Poster
from models.account import Account
from interfaces.props import Props
from datetime import datetime
from typing import List, Dict, Optional
from models.context import Context
from models.media import Media
from models.state import State
from models.postconfigs import PostConfigs
from dataclasses import dataclass, field

@dataclass
class Client(Searcher, Login, Deleter, Poster, Props):
    username : str
    password : str
    owner : str
    ctx : Context 
    collab_id : int = None
    collab_acc : Optional["Client"] = None
    paused : bool = False
    relogin : bool = False
    posts : List[Media] = field(default_factory=list)
    state : State = State()
    configs : PostConfigs = PostConfigs()
    credentials : Dict = field(default_factory=dict)
    created_at : datetime = datetime.now()

    def __init__(self, account: Account):
        for attr_name, attr_value in account.__dict__.items():
            setattr(self, attr_name, attr_value)

    def dict(self, main : bool = True):
        data ={
            "username": self.username,
            "password": self.password,
            "owner": self.owner,
            "collab_id": self.collab_id,
            "collab_acc": self.collab_acc.dict(False) if self.collab_acc else None,
            "paused": self.paused,
            "relogin": self.relogin,
            "posts": [post.dict() for post in self.posts],
            "state": self.state.dict(),
            "ctx": self.ctx.dict(),
            "configs": self.configs.dict(),
            "credentials": self.credentials,
            "created_at": self.created_at.isoformat(),
        }
        if main:
            data["created_at"]= self.created_at.isoformat()
        return data

    def json(self):
        return json.dumps(self.dict())

    def __str__(self):
        attrs = []
        for field_name, field_value in self.dict().items():
            attrs.append(f"{field_name}={field_value}")
        return f"Client({', '.join(attrs)})"







