import requests
import random
import time
import json
import logging
import traceback
import aiohttp
import asyncio
from awaits.awaitable import awaitable
from exceptions import *
from interfaces.util import IGUtils as ig
from instagrapi.utils import dumps


class Private:

    logger = logging.getLogger("instacb")
    logger.setLevel(logging.DEBUG)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    logger.addHandler(console_handler)

    def request_log2(self, response):
        self.logger.info(
            "%s [%s] %s %s (%s)",
            self.username,
            response.status_code,
            response.request.method,
            response.url,
            "{app_version}, {manufacturer} {model}".format(
                app_version=self.device_settings.get("app_version"),
                manufacturer=self.device.get("manufacturer"),
                model=self.device.get("model"),
            ),
        )

    def request_log(self, response):
        self.logger.info(
            "%s [%s] %s %s (%s)",
            self.username,
            response.status,
            response.method,
            response.url,
            "{app_version}, {manufacturer} {model}".format(
                app_version=self.device_settings.get("app_version"),
                manufacturer=self.device.get("manufacturer"),
                model=self.device.get("model"),
            ),
        )

    @awaitable
    def public_request(self, url: str, data: dict = None, headers: dict = {}, params: dict = None) -> dict:
        time.sleep(random.uniform(2, 3))
        url = "https://i.instagram.com/api/v1/" + \
            url if "i.instagram.com/" not in url else url
        timeout = 300
        while True:
            try:
                private = requests.session()
                private.headers.update(self.headers)
                private.headers.update(headers)
                with open("resources/proxies.txt", "r") as f:
                    proxes = f.read().splitlines()
                    proxy = random.choice(proxes)
                private.proxies = {
                    'http': 'http://' + proxy, 'https': 'http://' + proxy}

                if (data is not None):
                    private.headers['Content-type'] = "application/x-www-form-urlencoded; charset=UTF-8"
                    response = private.post(
                        url, data=data, params=params, timeout=timeout)
                else:
                    private.headers.pop("Content-type", None)
                    response = private.get(
                        url, params=params, timeout=timeout)
                break
            except (requests.exceptions.ProxyError, requests.exceptions.ConnectionError, requests.exceptions.Timeout, requests.exceptions.SSLError):
                print("Proxy error")
            except Exception as e:
                print(e)
                traceback.print_exc()

        try:
            Json = json.loads(str(response.text))
        except:
            Json = {}
        Text = str(response.text)
        Code = response.status_code
        self.request_log2(response)
        self.handle_response(Text, Code)
        return Json

    async def send_request(self, url: str, data: dict = None, headers: dict = {}, params: dict = None, proxiez=True, login=False, with_signature = True) -> dict:
        await asyncio.sleep(random.uniform(2, 3))
        url = "https://i.instagram.com/api/v1/" + url if "i.instagram.com/api/v1/" not in url else url
        base_headers = self.headers
        if headers:
            base_headers.update(headers)
        while True:
            try:
                with open("resources/proxies.txt", "r") as f:
                    proxes = f.read().splitlines()
                    proxy = random.choice(proxes)

                session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=10), headers=base_headers)
                if data is not None:
                    if 'SIGNATURE' not in data and with_signature:
                        data = ig().sign(dumps(data))
                    self.response = await session.post(url=url, data=data, proxy=f'http://{proxy}')
                else:
                    session.headers.pop("Content-type", None)
                    self.response = await session.get(url, params=params, proxy=f'http://{proxy}')
                try:
                    self.Json = await self.response.json()
                except:
                    self.Json = {}
                self.Text = await self.response.text()
                self.Code = self.response.status
                break
            except (aiohttp.ClientProxyConnectionError, aiohttp.ClientConnectionError, asyncio.TimeoutError, aiohttp.ClientSSLError):
                print("Proxy error")
            except Exception as e:
                print(e)
                traceback.print_exc()
            finally:
                await session.close()

        mid = self.response.headers.get("ig-set-x-mid")
        if mid:
            self.mid = mid
        rur = self.response.headers.get("ig-set-ig-u-rur")
        if rur:
            self.rur = rur
        claim = self.response.headers.get("ig-set-www-claim")
        if claim:
            self.www_claim = claim
        shbts = self.response.headers.get("Ig-Set-Ig-U-Shbts")
        if shbts:
            self.shbts = shbts
        shbid = self.response.headers.get("Ig-Set-Ig-U-Shbid")
        if shbid:
            self.shbid = shbid
        

        self.request_log(self.response)
        self.handle_response(self.Text, self.Code, self.twofac)

        return self.Json


    def handle_response(self, Text: str, Code: int, twofac: bool = None):
        if 'HACKED_LOCK' in Text or ("PHISH" in Text and 'challenge_type_enum' in Text):
            raise HackedLock
        if "Invalid media_id" in Text:raise MediaWriteFail
        if Code == 200:
            return True
        if Code == 302:
            raise ChallengeLocked
        if Code == 404:
            raise UserNotFound
        if Code >= 500:raise MethodNotAllowed
        if '"challenge_type_enum": "ESCALATION"' in Text:raise Striked
        if "logged_in_user" in Text:
            return True
        if 'Not authorized' in Text:
            raise PrivateUser
        if "two_factor_required" in Text and not twofac:
            raise TwoFacRequired
        if "two_factor_required" in Text and twofac:
            return True
        if "login_required" in Text or "require_login" in Text or Code == 401:
            raise NotLoggedIn
        if "consent_required" in Text:
            raise ConsentRequired
        if '"comment_error_key":"comment_si_blocked"' in Text or "Try Again Later" in Text:
            raise ActionBlocked
        if "https://www.instagram.com/accounts/suspended/" in Text:
            raise Suspended
        if 'HACKED_LOCK' in Text or ("PHISH" in Text and 'challenge_type_enum' in Text):
            raise HackedLock
        if "checkpoint_required" in Text or ("logged_in_user" in Text and "Instagram User" in Text):
            raise ChallengeLocked("Challenge Blocked Account")
        if "api_path" in Text:
            raise ChallengeCodeRequired()
        if "challenge_required" in Text or "checkpoint_required" in Text or ("logged_in_user" in Text and "Instagram User" in Text):
            raise ChallengeLocked("Challenge Blocked Account")
        if "invalid_credentials" in Text or "Invalid Parameters" in Text or "bad_password" in Text or "invalid_user" in Text or "sms_code_validation_code_invalid" in Text:
            raise InvalidCredentials(self.Text)
        if 'scraping' in Text or "wait a few minutes" in Text:
            raise ScrapeBlock
        if "405 Not Allowed" in Text:
            return True
        else:
            print("rasie the bad")
            raise BadRequest(Text)
