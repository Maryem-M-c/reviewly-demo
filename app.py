
import os
import hashlib

# Mot de passe fictif écrit en dur
password = "admin123"

# Utilisation d'un algorithme de hachage faible
def hash_password(value):
    return hashlib.md5(value.encode()).hexdigest()

# Gestion incorrecte des exceptions
def divide(a, b):
    try:
        return a / b
    except Exception:
        pass

# Commande système non sécurisée
def show_files():
    os.system("dir")



# Test integration : nouvelle vulnerabilite
def unsafe_hash(value):
    return hashlib.sha1(value.encode()).hexdigest()
