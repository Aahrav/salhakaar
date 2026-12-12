
import json
import gzip
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Fallback key from the JavaScript
KEY_HEX = "6db6c72e9876f2b4a5d1c3e8f9a0b2c4d6e8f0a2b4c6d8e0f2a4b6c8d0e2f4a6"

# Replace with values from Burp
payload = {
    "_enc": True,
    "iv": "412c7fd8f515b60527574a33",
    "data": "ac06a557a46331fca7ba10cc146f011a6410553d2529634570fcb9f48bfa6cb2ccb67523af93849b624c0a7a9736b6872712ec1539ed69feb14802a6cae73dc207272f"
}

key = bytes.fromhex(KEY_HEX)[:32]
iv = bytes.fromhex(payload["iv"])
ciphertext = bytes.fromhex(payload["data"])

# AES-256-GCM decryption
plaintext = AESGCM(key).decrypt(iv, ciphertext, None)

# GZIP decompression if required
if plaintext.startswith(b"\x1f\x8b"):
    plaintext = gzip.decompress(plaintext)

# Parse JSON
result = json.loads(plaintext.decode("utf-8"))

print(json.dumps(result, indent=2))
