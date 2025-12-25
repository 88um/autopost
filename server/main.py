from fastapi import FastAPI
from routes.accounts import acc_router
from routes.customers import customer_router
from routes.logs import log_router
from routes.users import user_router
from configs import *


app = FastAPI()

app.include_router(acc_router)
app.include_router(customer_router)
app.include_router(log_router)
app.include_router(user_router)


@app.on_event("startup")
def create_tables():
    # Create the table if it doesn't exist
    Base.metadata.create_all(bind=engine)



@app.get("/")
async def hello():
    return {"message" : "hello2"}



if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)
