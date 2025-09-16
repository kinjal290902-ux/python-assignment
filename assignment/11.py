from Crypto.Cipher import AES
import hashlib
import base64
def pad(text):
    return text + (16 - len(text) % 16) * chr(16 - len(text) % 16)
def unpad(text):
    return text[:-ord(text[-1])]
    correct_username = "admin"
    key = hashlib.sha256("my_secret_key".encode()).digest()
def encrypt_password(password):
    cipher = AES.new(key, AES.MODE_ECB)
    encrypted = cipher.encrypt(pad(password).encode())
    return base64.b64encode(encrypted).decode()
def decrypt_password(enc_password):
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(base64.b64decode(enc_password))
    return unpad(decrypted.decode())
stored_encrypted_password = encrypt_password("123") # stored in DB
username = input("Enter username: ")
password = input("Enter password: ")
entered_encrypted_password = encrypt_password(password)
if username == correct_username and entered_encrypted_password ==stored_encrypted_password:
 print("Login successful! Welcome,", username)
else:
 print("Invalid username or password!")