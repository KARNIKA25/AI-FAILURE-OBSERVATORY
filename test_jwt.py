from app.security.jwt import create_access_token, decode_access_token

token = create_access_token("karnika@example.com")

print("TOKEN:")
print(token)

print()

print("PAYLOAD:")
print(decode_access_token(token))
