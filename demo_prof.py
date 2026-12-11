import os
import subprocess
import hashlib

def execute_command(user_input):
    os.system(user_input)

def calculate(expression):
    return eval(expression)

def run_command(command):
    subprocess.run(command, shell=True)

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()