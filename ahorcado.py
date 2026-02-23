import random  # importar librerías

palabras_secretas = ["cocacola","mariposa","violinista","tonalidades","calculadora","ventana","bolincha"]

palabra = random.choice(palabras_secretas)
progreso = ["_"] * len(palabra)

intentos = 7
letras_usadas = []

print(" Juego Ahorcado")

while intentos > 0 and "_" in progreso:
    # Mostrar estado del juego
    print("\nPalabra:", " ".join(progreso))
    print("Intentos restantes:", intentos)
    print("Letras usadas:", letras_usadas)
    
    # Pedir letra
    letra = input("Adivina una letra: ").lower()
    
    # Validar letra
    if len(letra) != 1 or not letra.isalpha():
        print("Ingresa solo una letra.")
        continue

    # Evitar letras repetidas
    if letra in letras_usadas:
        print("Ya usaste esa letra.")
        continue

    letras_usadas.append(letra)
    
    # Revisar si la letra está en la palabra
    if letra in palabra:
        print("Correcto!")
        for i in range(len(palabra)):
            if palabra[i] == letra:
                progreso[i] = letra
    else:
        print("Incorrecto.")
        intentos -= 1

# Resultado final
if "_" not in progreso:
    print("\n ¡Ganaste! La palabra era:", palabra)
else:
    print("\n Perdiste. La palabra era:", palabra)
    
    

