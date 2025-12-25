from enum import Enum


class MediaTypes(str, Enum):
    PIC = "pic"
    REEL = "reel"
    ALBUM = "album"


    @staticmethod
    def get(index: int) -> str:
        index = int(index)
        valid_indexes = [1, 2, 8]
        assert index in valid_indexes
        types = {
            1: MediaTypes.PIC,
            2: MediaTypes.REEL,
            8: MediaTypes.ALBUM
        }
        return types[index]



