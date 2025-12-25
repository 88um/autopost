from typing import List, Optional, Dict
from models.logmodel import Log
from models.enums.methods import Methods

class LogData:
    async def get_logs(self, username : str) -> List[str]:
        data = (await self.send_request(f"logs/{username}",method=Methods.GET)).get("logs")
        return data

    async def add_log(self, acc : Log):
        (await self.send_request("logs", data=acc.json(), method=Methods.POST))


    
