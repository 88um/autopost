import requests
from typing import List, Optional, Dict
from .customerdata import CustomerData
from .accountdata import AccountData
from .logdata import LogData
from .userdata import UserData
from models.enums.methods import Methods
from awaits.awaitable import awaitable
class DataController(CustomerData,AccountData,LogData,UserData):

    @awaitable
    def send_request(self, endpoint : str, method : Methods, data : dict = None) -> Dict:
        url = 'http://0.0.0.0:8001/'+ endpoint
        try:
                response = method(url, data=data)
                return response.json()
        except:
            return {}



root = DataController()

    