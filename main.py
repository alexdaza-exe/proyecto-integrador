
from funciones import utilerias

palabras = ["juego", "manos", "silicon",
            "clonacion", "pera", "astilla",
            "frase", "imperio", "television",
            "perro", "gato"]

nombre = input("Ingresa tu nombre: ").strip()

while nombre == "":
    nombre = input("Ingresa un nombre valido: ").strip()

while True:
    print("\n=== JUEGO DEL AHORCADO ===")
    print("1. Jugar")
    print("2. Salir")

    try:
        opcion = int(input("Selecciona una opcion: "))
    except ValueError:
        print("Debes ingresar un numero entero.")
        continue

    if opcion == 1:

        palabra = utilerias.elegir_palabra(palabras)
        letras_usadas = []
        intentos = 5
        puntos = 0

        while intentos > 0:

            resultado = utilerias.mostrar_palabra(palabra, letras_usadas)

            print(f"\nPalabra: {resultado}")
            print(f"Intentos restantes: {intentos}")
            print(f"Puntuacion: {puntos}")
            print(f"Letras utilizadas: {letras_usadas}")

            if resultado == palabra:
                puntos += 50
                print(f"¡Ganaste, {nombre}! +50 puntos")
                break

            letras = input("Ingresa letras o la palabra completa: ").lower().strip()

            if letras == palabra:
                puntos += 100
                print(f"¡Adivinaste la palabra completa, {nombre}! +100 puntos")
                break

            elif len(letras) == len(palabra) and letras.isalpha():
                puntos -= 20
                intentos -= 1
                print("Palabra incorrecta. -20 puntos")
                continue

            if not utilerias.validar(letras, letras_usadas):
                print("Letras invalidas, repetidas o utilizadas.")
                continue

            if utilerias.comprobar(palabra, letras):

                for letra in letras:
                    letras_usadas.append(letra)

                puntos_anteriores = puntos
                puntos = utilerias.calcularpuntos(puntos, True, len(letras))

                print(f"¡Acertaste {len(letras)} letra(s)!")
                print(f"Ganaste {puntos - puntos_anteriores} puntos.")

            else:

                puntos_anteriores = puntos
                puntos = utilerias.calcularpuntos(puntos, False, len(letras))
                intentos -= 1

                print("Una o varias letras son incorrectas.")
                print(f"Perdiste {puntos_anteriores - puntos} puntos.")

        if intentos == 0:
            print("¡Perdiste!")

        print("\n=== RESULTADOS ===")
        print(f"Jugador: {nombre}")
        print(f"Palabra secreta: {palabra}")
        print(f"Puntuacion final: {puntos}")

    elif opcion == 2:
        print(f"Gracias por jugar, {nombre}.")
        break

    else:
        print("Opcion no valida.")