from enum import Enum

class PostTypes(str, Enum):
    SAVED = "saved"
    SCRAPED = "scraped"