import json, gzip
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY_HEX = "6db6c72e9876f2b4a5d1c3e8f9a0b2c4d6e8f0a2b4c6d8e0f2a4b6c8d0e2f4a6"

payload = {"_enc": True, "iv": "2dcc3b0038a13b7595b40740", "data": "b290489cc33d8301e2927922d0505276497633c065d3b3075a8bcee6c74c6e82315829692e4449dc94c67c3fdf67f0bc564886ca10c36b2babb4420e916c384fff617b65a7264c02f3e3593b38306b7c848a"}

key = bytes.fromhex(KEY_HEX)[:32]
iv = bytes.fromhex(payload["iv"])
ciphertext = bytes.fromhex(payload["data"])
plaintext = AESGCM(key).decrypt(iv, ciphertext, None)
if plaintext.startswith(b"\x1f\x8b"):
    plaintext = gzip.decompress(plaintext)
result = json.loads(plaintext.decode("utf-8"))
print(json.dumps(result, indent=2))
