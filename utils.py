import os


def show_files():
    os.system("dir")


def divide(a, b):
    try:
        return a / b
    except Exception:
        pass