class NotLoggedIn(Exception):
    pass

class TwoFacRequired(Exception):
    pass

class ChallengeCodeRequired(Exception):
    pass

class MethodNotAllowed(Exception):
    pass

class InvalidCredentials(Exception):
    pass

class RateLimited(Exception):
    pass

class UserNotFound(Exception):
    pass

class ClientError(Exception):
    pass

class MediaNotFound(Exception):
    pass

class UserMediaNotFound(Exception):
    msg=""
    pass

class PrivateUser(Exception):
    pass

class PostNotFound(Exception):
    pass

class MediaWriteFail(Exception):
    pass

class AlbumConfigureFail(Exception):
    pass

class IPBlocked(Exception):
    pass

class MediaNotUploaded(Exception):
    pass

class InvalidUser(Exception):
    pass

class InvalidAspectRatio(Exception):
	pass

class InvalidTwoFac(Exception):
	pass

class Striked(Exception):
    pass

class ConsentRequired(Exception):
    pass

class BadRequest(Exception):
    pass

class ActionBlocked(Exception):
    pass

class ChallengeLocked(Exception):
    pass

class CollabFail(Exception):
    pass

class AlbumWriteFail(Exception):
    pass

class ScrapeBlock(Exception):
    pass

class Suspended(Exception):
    pass

class HackedLock(Exception):
    pass

class MediaWriteFail(Exception):
    pass

class Finished(Exception):
    pass

class SubExpired(Exception):
    pass