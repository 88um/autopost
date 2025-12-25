from .basemodels import BaseModels
from .enums.state_types import StateTypes
from .enums.collecting_types import CollectingStateTypes
from typing import List, Optional
from .media import Media

class PostingState(BaseModels):
    done: int = 0
    error: int = 0

class DeleteState(BaseModels):
    posts_number: int
    likes_number: int
    comments_number: int
    delay: float
    age: int
    posts: List[Media] = []
    done: int = 0
    error: int = 0

class CollectingState(BaseModels):
    type : CollectingStateTypes
    posts_number: int
    likes_number: int
    comments_number: int
    delay : Optional[int]
    target_id: Optional[int]
    target_user: Optional[str]
    cursor : Optional[str]
    age : Optional[int]
    posts: List[Media] = []


class State(BaseModels):
    #What if posting and then stop while rest time and then replace? Loop happens if the acc is in memeory
    delete_state: Optional[DeleteState]
    collect_state: Optional[CollectingState]
    posting_state: Optional[PostingState]


    def clear(self, types: Optional[List[StateTypes]] = None):
        if types is None or StateTypes.COLLECTING in types:
            self.collect_state = None
        if types is None or StateTypes.DELETING in types:
            self.delete_state = None
        if types is None or StateTypes.POSTING in types:
            self.posting_state = None
