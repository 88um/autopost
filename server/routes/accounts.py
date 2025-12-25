from fastapi import APIRouter, HTTPException
from configs import *

acc_router = APIRouter()

@acc_router.get("/accounts")
def get_all_accounts():
    # Retrieve all accounts
    db = SessionLocal()
    accounts = db.query(Account).all()
    return {"accounts": accounts}



@acc_router.get("/accounts/{username}")
def get_account(username: str):
    # Retrieve an account by username
    db = SessionLocal()
    account = db.query(Account).get(username)

    return {"account": account}



@acc_router.get("/backup/{username}")
def get_backup_account(username: str):
    # Retrieve an account by username
    db = SessionLocal()
    account = db.query(BackupAccount).get(username)
    return {"account": account}



@acc_router.post("/accounts")
def create_account(acc: AccountWrapper):
    try:
        db = SessionLocal()
        # Create a new account
        new_account = Account(**acc.dict())
        backup = db.query(BackupAccount).filter(BackupAccount.username == acc.username).first()

        # Add the account to the database
        
        if not backup:
            backup = BackupAccount(**acc.dict())
            db.add(backup)
        else:
            for attr, value in acc.dict().items():
                setattr(backup, attr, value)
        # Check if a backup account already exists
        db.add(new_account)
        db.commit()
        db.refresh(new_account)
        db.refresh(backup)

        return {"message": "Account created successfully", "account": new_account}
    except (IntegrityError, IERROR):
        db.rollback()
        raise HTTPException(status_code=400, detail="Account already exists")




@acc_router.delete("/accounts/{username}")
def delete_account(username :str):
    # Delete an account by username
    db = SessionLocal()
    account = db.query(Account).filter(Account.username == username).first()


    if account:
        db.delete(account)
        db.commit()
        return {"message": "Account deleted successfully"}

    raise HTTPException(status_code=404, detail="Account not found")


@acc_router.delete("/backup/{username}")
def delete_account(username :str):
    # Delete an account by username
    db = SessionLocal()
    account = db.query(BackupAccount).filter(BackupAccount.username == username).first()


    if account:
        db.delete(account)
        db.commit()
        return {"message": "Account deleted successfully"}

    raise HTTPException(status_code=404, detail="Account not found")


@acc_router.put("/accounts")
def update_account(acc : AccountWrapper):
    # Update an existing account
    db = SessionLocal()
    existing_account = db.query(Account).get(acc.username)
    backup = db.query(BackupAccount).get(acc.username)
    

    if existing_account:
        for attr, value in acc.dict().items():
            if hasattr(Account, attr):
                setattr(existing_account, attr, value)
                setattr(backup, attr, value)
        db.commit()
        db.refresh(existing_account)
        db.refresh(backup)
        return {"message": "Account updated successfully", "account": existing_account}

    raise HTTPException(status_code=404, detail="Account not found")