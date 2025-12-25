from typing import List, Optional, Dict
from models.enums.methods import Methods
from models.account import AccountWrapper, Account

class AccountData:
    
    async def get_all_accounts(self) -> List[Account]:
        from client import Client
        data = (await self.send_request(f"accounts",method=Methods.GET)).get("accounts")
        accs = [(Account.parse_obj(acc)) for acc in data]
        accs = [Client(acc) for acc in accs]
        for acc in accs:
            if acc.collab_acc:
                acc.collab_acc = Client(acc.collab_acc)
                acc.collab_acc.set_credentials()
        [acc.set_credentials() for acc in accs]
        return accs

    async def get_account(self, username : str, table : str = "accounts") -> Optional[Account]:
        from client import Client
        data = (await self.send_request(f"{table}/{username}",method=Methods.GET)).get("account")
        if data:
            acc = Account.parse_obj(data)
            acc = Client(acc)
            if acc.collab_acc:
                acc.collab_acc = Client(acc.collab_acc)
                acc.collab_acc.set_credentials()
            acc.set_credentials()
            return acc

    async def add_account(self, acc : Account) -> Optional[Account]:
        acc = AccountWrapper(**acc.dict())
        data = (await self.send_request(f"accounts", data=acc.json(), method=Methods.POST)).get("account")
        if data:
            return Account.parse_obj(data)
    
    async def update_account(self, acc : Account) -> Optional[Account]:
        acc = AccountWrapper(**acc.dict())
        data = (await self.send_request(f"accounts", data=acc.json(), method=Methods.PUT))
        data = data.get("account")
        if data:
            return Account.parse_obj(data)
    
    async def delete_account(self, username : str, table : str = "accounts"):
        await self.send_request(f"{table}/{username}", method=Methods.DELETE)