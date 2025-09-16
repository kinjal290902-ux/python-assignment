import base64
text = "Hello$World"
encoded = base64.b64encode(text.encode("utf-8"))
print("Base64 Encoded:", encoded.decode("utf-8"))