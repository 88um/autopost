from typing import List
from .account import Account, datetime
from .basemodels import BaseModels



class Customer(BaseModels):
    name : str
    user_id : str
    channel_id : str
    expire_at: datetime
    accounts : List[Account] = []

    def is_expired(self) -> bool:
        current_time = datetime.now()
        return self.expire_at < current_time


