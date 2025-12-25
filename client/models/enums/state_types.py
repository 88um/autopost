from enum import Enum

class StateTypes(str, Enum):
    POSTING = "posting"
    COLLECTING = "collecting"
    DELETING = "deleting"