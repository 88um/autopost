import base64
import json
import urllib.parse
import time
import requests
import random
import uuid
import hmac
import hashlib
from awaits.awaitable import awaitable


class IGUtils:

    def parse_authorization(self, authorization) -> dict:
        try:
            b64part = authorization.rsplit(':', 1)[-1]
            return json.loads(base64.b64decode(b64part))
        except Exception as e:
            print(e)
        return {}

    def sign(self, data) -> str:
        return "signed_body=SIGNATURE.{data}".format(data=urllib.parse.quote_plus(data))

    def generate_uuid(self, prefix: str = '', suffix: str = '') -> str:
        return f'{prefix}{uuid.uuid4()}{suffix}'

    def generate_android_device_id(self, ) -> str:
        return "android-%s" % hashlib.sha256(str(time.time()).encode()).hexdigest()[:16]

    def generate_jazoest(self, symbols: str) -> str:
        amount = sum(ord(s) for s in symbols)
        return f'2{amount}'

    def gen_user_breadcrumb(self, size: int) -> str:
        key = "iN4$aGr0m"
        dt = int(time.time() * 1000)
        time_elapsed = random.randint(
            500, 1500) + size * random.randint(500, 1500)
        text_change_event_count = max(1, size / random.randint(3, 5))
        data = "{size!s} {elapsed!s} {count!s} {dt!s}".format(
            **{"size": size, "elapsed": time_elapsed, "count": text_change_event_count, "dt": dt, })
        return "{!s}\n{!s}\n".format(base64.b64encode(hmac.new(key.encode("ascii"), data.encode("ascii"), digestmod=hashlib.sha256).digest()), base64.b64encode(data.encode("ascii")), )

    @awaitable
    def password_encrypt(self, password) -> str:
        from Cryptodome.Cipher import AES, PKCS1_v1_5
        from Cryptodome.PublicKey import RSA
        from Cryptodome.Random import get_random_bytes
        publickeyid, publickey = self.password_publickeys()
        session_key = get_random_bytes(32)
        iv = get_random_bytes(12)
        timestamp = str(int(time.time()))
        decoded_publickey = base64.b64decode(publickey.encode())
        recipient_key = RSA.import_key(decoded_publickey)
        cipher_rsa = PKCS1_v1_5.new(recipient_key)
        rsa_encrypted = cipher_rsa.encrypt(session_key)
        cipher_aes = AES.new(session_key, AES.MODE_GCM, iv)
        cipher_aes.update(timestamp.encode())
        aes_encrypted, tag = cipher_aes.encrypt_and_digest(
            password.encode("utf8"))
        size_buffer = len(rsa_encrypted).to_bytes(2, byteorder='little')
        payload = base64.b64encode(b''.join([
            b"\x01",
            publickeyid.to_bytes(1, byteorder='big'),
            iv,
            size_buffer,
            rsa_encrypted,
            tag,
            aes_encrypted
        ]))
        return f"#PWD_INSTAGRAM:4:{timestamp}:{payload.decode()}"

    def password_publickeys(self):
        i = requests.session()
        i.headers.update({
            "Connection": "Keep-Alive",
            "Accept": "*/*",
            "Accept-Encoding": "gzip,deflate",
            "Accept-Language": "en-US",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_13_6) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/11.1.2 Safari/605.1.15",
        })
        while True:
            try:
                with open("resources/proxies.txt", "r") as f:
                    proxes = f.read().splitlines()
                    proxy = random.choice(proxes)

                proxies = {'http': 'http://' + proxy,
                           'https': 'http://' + proxy}
                resp = i.get(
                    url='https://i.instagram.com/api/v1/qe/sync/', proxies=proxies)
                break
            except:
                pass
        publickeyid = int(resp.headers.get(
            'ig-set-password-encryption-key-id'))
        publickey = resp.headers.get('ig-set-password-encryption-pub-key')
        return publickeyid, publickey
