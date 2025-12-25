from fastapi import APIRouter, HTTPException
from configs import *

customer_router = APIRouter()


@customer_router.get("/customers")
def get_all_customers():
    # Retrieve all customers
    db = SessionLocal()
    customers = db.query(Customer).all() or []
    return {"customers": customers}


@customer_router.get("/customers/{user_id}")
def get_customer(user_id: str):
    # Retrieve a customer by username
    db = SessionLocal()
    customer = db.query(Customer).filter(Customer.user_id == user_id).first()

    return {"customer": customer}



@customer_router.post("/customers")
def create_customer(customer: CustomerModel):
    try:
        # Create a new customer
        new_customer = Customer(**customer.dict())

        # Add the customer to the database
        db = SessionLocal()
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)

        return {"message": "Customer created successfully", "customer": new_customer}
    except (IntegrityError, IERROR):
        db.rollback()
        raise HTTPException(status_code=400, detail="Customer already exists")




@customer_router.delete("/customers/{user_id}")
def delete_customer(user_id: str):
    # Delete a customer by username
    db = SessionLocal()
    customer = db.query(Customer).filter(Customer.user_id == user_id).first()

    if customer:
        db.delete(customer)
        db.commit()
        return {"message": "Customer deleted successfully"}

    raise HTTPException(status_code=404, detail="Customer not found")


@customer_router.put("/customers")
def update_customer(customer: CustomerModel):
    # Update an existing customer
    db = SessionLocal()
    existing_customer = db.query(Customer).filter(Customer.user_id == customer.user_id).first()

    if existing_customer:
        for attr, value in customer.dict().items():
            if attr!= "user_id" and attr!="accounts":
                setattr(existing_customer, attr, value)
        db.commit()
        db.refresh(existing_customer)
        return {"message": "Customer updated successfully", "customer":existing_customer}

    raise HTTPException(status_code=404, detail="Customer not found")
