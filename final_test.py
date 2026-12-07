import hashlib

password = "demo_password_123"

def hash_password(value):
    return hashlib.md5(value.encode()).hexdigest()

def divide(a, b):
    try:
        return a / b
    except Exception:
        pass