from typing import List, Optional, Dict
from models.customer import Customer
from models.enums.methods import Methods

customers_dict : Dict[str, Customer]= {}

class CustomerData:
    async def get_all_customers(self) -> List[Customer]:

        data = (await self.send_request(f"customers",method=Methods.GET)).get("customers")
        customers = [Customer.parse_obj(acc) for acc in data]
        for customer in customers:
            customer.accounts = [acc for acc in await self.get_all_accounts() if acc.owner==customer.user_id]
            customers_dict[customer.user_id] = customer
        return customers

    async def get_customer(self, user_id: str) -> Optional[Customer]:
        if customers_dict.get(user_id):
            return customers_dict.get(user_id)
        data = (await self.send_request(f"customers/{user_id}",method=Methods.GET)).get("customer")
        if data:
            customer = Customer.parse_obj(data)
            customer.accounts = [acc for acc in await self.get_all_accounts() if acc.owner==customer.user_id]
            customers_dict[customer.user_id] = customer
            return customer

    async def add_customer(self, acc : Customer) -> Optional[Customer]:
        data =  (await self.send_request(f"customers", data=acc.json(), method=Methods.POST)).get("customer")
        if data:
            customer = Customer.parse_obj(data)
            customers_dict[customer.user_id] = customer
            return customer
    
    async def update_customer(self, acc : Customer) -> Optional[Customer]:
        if customers_dict[acc.user_id] == acc:return
        data = ( await self.send_request(f"customers", data=acc.json(), method=Methods.PUT)).get("customer")
        if data:
            customer = Customer.parse_obj(data)
            customers_dict[customer.user_id] = customer
            return customer
    
    async def delete_customer(self, user_id : str):
        customers_dict.pop(user_id, None)
        await self.send_request(f"customers/{user_id}", method=Methods.DELETE)