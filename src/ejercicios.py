import random


def cifradocesar(mensaje, despla):
    cifrado = ""
    for letra in mensaje:
        if letra.isupper():
            pos = (ord(letra) - ord('A') + despla) % 26
            cifrado += chr(pos + ord('A'))
        elif letra.islower():
            pos = (ord(letra) - ord('a') + despla) % 26
            cifrado += chr(pos + ord('a'))
        else:
            cifrado += letra
    return cifrado


def eliminarregistro(lista):
    vistos = {}
    for alumno in lista.copy():
        if alumno["name"] is None or alumno["name"].strip() == "":
            lista.remove(alumno)
        elif alumno["grade"] is None or alumno["grade"] == "" or not alumno["grade"].isdigit():
            lista.remove(alumno)
        else:
            alumno["name"] = alumno["name"].strip().title()
            alumno["status"] = alumno["status"].title()
            if alumno["name"] not in vistos:
                vistos[alumno["name"]] = alumno
            elif int(alumno["grade"]) > int(vistos[alumno["name"]]["grade"]):
                vistos[alumno["name"]] = alumno
    return list(vistos.values())


def amigoinvisible(nombres):
    receptores = nombres.copy()
    random.shuffle(receptores)
    while any(nombres[i] == receptores[i] for i in range(len(nombres))):
        random.shuffle(receptores)
    resultado = {}
    for i in range(len(nombres)):
        resultado[nombres[i]] = receptores[i]
    return resultado
