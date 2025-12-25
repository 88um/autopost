from fastapi import APIRouter, HTTPException
from configs import *

user_router = APIRouter()

@user_router.get("/users/{username}")
def get_user(username: str):
    db = SessionLocal()
    # Retrieve a user by username
    user = db.query(User).filter(User.username == username).first()
    if not user:
        user = db.query(User).filter(User.user_id == username).first()

    return {"user": user}




@user_router.post("/users")
def create_user(user: UserModel):
    try:
        # Create a new user
        db = SessionLocal()
        new_user = User(**user.dict())

        # Add the user to the database
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {"message": "User created successfully", "user": new_user}
    except (IntegrityError, IERROR) as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="User already exists")

@user_router.put("/users")
def update_user(user: UserModel):
    # Update an existing user
    db = SessionLocal()
    existing_user = db.query(User).filter(User.username == user.username).first()

    if existing_user:
        for attr, value in user.dict(exclude_unset=True).items():
            if attr!= "username":
                setattr(existing_user, attr, value)
        db.commit()
        db.refresh(existing_user)
        return {"message": "User updated successfully", "user": existing_user}

    raise HTTPException(status_code=404, detail="User not found")