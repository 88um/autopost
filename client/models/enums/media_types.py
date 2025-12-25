from enum import Enum


class MediaTypes(str, Enum):
    PIC = "pic"
    REEL = "reel"
    ALBUM = "album"


    @staticmethod
    def get(index: int) -> str:
        try:index = int(index)
        except:pass
        valid_indexes = [1, 2, 8, 'pic', "reel","album"]
        assert index in valid_indexes
        types = {
            1: MediaTypes.PIC,
            2: MediaTypes.REEL,
            8: MediaTypes.ALBUM,
            'pic': MediaTypes.PIC,
            'reel': MediaTypes.REEL,
            'album': MediaTypes.ALBUM
        }
        return types[index]



