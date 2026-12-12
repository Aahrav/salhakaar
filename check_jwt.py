import jwt
import datetime

# JWT_TOKEN removed for git safety — provide your own token at runtime if needed
# To decode: jwt.decode(your_token, options={"verify_signature": False})

try:
    # Decode without signature verification to inspect payload claims
    # payload = jwt.decode(your_token, options={"verify_signature": False})

    print("=== Decoded JWT Claims ===")
    # for key, value in payload.items():
    #     if key in ["iat", "exp"]:
    #         dt = datetime.datetime.fromtimestamp(value, datetime.timezone.utc)
    #         print(f"{key}: {value} ({dt.strftime('%Y-%m-%d %H:%M:%S UTC')})")
    #     else:
    #         print(f"{key}: {value}")

except Exception as e:
    print(f"Error decoding JWT: {e}")
