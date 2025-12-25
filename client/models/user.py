from .basemodels import BaseModels

class User(BaseModels):
    user_id : str
    username : str
    pfp: str
    private : bool