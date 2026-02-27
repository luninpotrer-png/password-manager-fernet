from cryptography.fernet import Fernet
import json
from json import JSONDecodeError

def generar_key():
    clave = Fernet.generate_key().decode()
    with open("clave.json", "w") as key:
        json.dump({"clave" : clave}, key, indent = 4)

def cargar_key():
    try:

        with open("clave.json", "r") as key:
            datos = json.load(key)
            return datos["clave"].encode()

    except (FileNotFoundError,JSONDecodeError):
        return []

def cifrar_key(password):
    fernet = Fernet(cargar_key())
    return fernet.encrypt(password.encode()).decode()

def descifrar_key(password_cifrada):
    fernet = Fernet(cargar_key())
    return fernet.decrypt(password_cifrada.encode()).decode()


