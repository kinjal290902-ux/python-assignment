import hashlib
correct_username = "admin"
correct_password_hash = hashlib.sha256("123".encode()).hexdigest()
username = input("Enter username: ")
password = input("Enter password: ")
entered_password_hash = hashlib.sha256(password.encode()).hexdigest()
if username == correct_username and entered_password_hash == correct_password_hash:
 print("Login successful! Welcome,", username)
else:
 print("Invalid username or password!")
