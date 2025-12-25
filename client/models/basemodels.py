from pydantic import BaseModel

class BaseModels(BaseModel):
    class Config:
        arbitrary_types_allowed = True

    