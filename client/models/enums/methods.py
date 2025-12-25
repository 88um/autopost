from enum import Enum
from requests import Response
import requests

class Methods(Enum):
    PUT  = requests.put
    POST  = requests.post
    GET  = requests.get
    DELETE  = requests.delete

