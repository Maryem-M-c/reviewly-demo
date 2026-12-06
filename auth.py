import hashlib

password = "fake_password123"


def hash_password(value):
    return hashlib.md5(value.encode()).hexdigest()