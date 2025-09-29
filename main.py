from Crypto.Cipher import AES
import json, base64

# Sample input values
email = "user@example.com"
password = "MyPassword123"
recaptcha_token = "RECAPTCHA_RESPONSE_TOKEN"

# Construct JSON payload string
payload = {
    "email": email,
    "password": password,
    "recaptchaResponse": recaptcha_token
}
json_payload = json.dumps(payload)

# AES-256 key (32 bytes) from config and a 16-byte zero IV
key = b"Yp3s6v9y$B&E)H+MbQeThWmZq4t7w!z%"   # 32-byte secret key
iv = b"\x00" * 16                          # 16-byte IV of all zeros

# PKCS#7 padding for block size 16
data_bytes = json_payload.encode('utf-8')
pad_len = 16 - (len(data_bytes) % 16)
if pad_len == 0: 
    pad_len = 16
data_bytes += bytes([pad_len]) * pad_len

# Encrypt using AES-CBC
cipher = AES.new(key, AES.MODE_CBC, iv)
ciphertext = cipher.encrypt(data_bytes)

# Base64-encode the ciphertext
encrypted_base64 = base64.b64encode(ciphertext).decode('utf-8')
print("Encrypted payload (Base64):", encrypted_base64)
