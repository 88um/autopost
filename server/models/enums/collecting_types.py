from enum import Enum

class CollectingStateTypes(str, Enum):
    POSTING = "posting"
    DELETING = "deleting"