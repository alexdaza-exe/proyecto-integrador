import random

def elegir_palabra(palabras):
    return random.choice(palabras)


def mostrar_palabra(palabra, letras_usadas):
    resultado = ""

    for letra in palabra:
        if letra in letras_usadas:
            resultado += letra
        else:
            resultado += "_"

    return resultado


def calcularpuntos(puntos, acierto, cantidad):
    if acierto:
        puntos += cantidad * 10
        puntos += (cantidad - 1) * 5
    elif cantidad == 1:
        puntos -= 5
    else:
        puntos -= 10

    return puntos

def validar(letras, letras_usadas):
    if letras == "":
        return False
    elif not letras.isalpha():
        return False

    repetidas = []

    for letra in letras:
        if letra in letras_usadas:
            return False
        elif letra in repetidas:
            return False
        else:
            repetidas.append(letra)

    return True

def comprobar(palabra, letras):
    for letra in letras:
        if letra not in palabra:
            return False

    return True