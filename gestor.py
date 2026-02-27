import hashlib
import json
from json import JSONDecodeError

def hashear(password):
    return hashlib.sha256(password.encode()).hexdigest()

def cargar_datos():
    try:
        with open("datos.json", "r") as datos:
            return json.load(datos)
    except (FileNotFoundError,JSONDecodeError):
        return []

def guardar_datos(datos):
    with open("datos.json", "w") as d:
        return json.dump(datos,d,indent=4)

def configurar_master(password):
    datos = {
        "master" : hashear(password),
        "bovedas" : {
            "Redes Sociales" : [],
            "Trabajo" : [],
            "Bancos" : []
        }
    }
    guardar_datos(datos)

def verificar_master(intentos,masterkey):
    if hashear(intentos) == masterkey:
        return True
    else:
        return False