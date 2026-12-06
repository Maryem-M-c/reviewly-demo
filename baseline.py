import hashlib


def hash_value(value):
    return hashlib.md5(value.encode()).hexdigest()


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b