import hashlib

password = "fake_password123"


def hash_value(value):
    return hashlib.md5(value.encode()).hexdigest()


def add(a, b):
    return a + b