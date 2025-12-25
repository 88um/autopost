from .basemodels import BaseModels

class Target(BaseModels):
    user : str
    likes : int
    comments : int