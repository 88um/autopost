from typing import List
from .account import Account, datetime
from .basemodels import BaseModels



class Customer(BaseModels):
    name : str
    user_id : str
    channel_id : str
    expire_at: datetime
    accounts : List[Account] = []


