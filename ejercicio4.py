nombre = input("¿Cuál es tu nombre? ")

while True:
    try:
        edad = int(input("¿Cuántos años tienes? "))
        break
    except ValueError:
        print("Por favor, ingresa un número entero válido para la edad.")

while True:
    try:
        altura = float(input("¿Cuál es tu altura en metros? "))
        break
    except ValueError:
        print("Por favor, ingresa un número válido para la altura (usa punto decimal si es necesario).")

print(f"Hola {nombre}, tienes {edad} años y mides {altura} metros.")
