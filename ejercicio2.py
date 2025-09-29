def saludar(nombre):
    return f"Hola, {nombre}!"

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def saludar(nombre):
    return f"Hola, {nombre}!"

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

# Solicitar datos al usuario
nombre = input("¿Cuál es tu nombre? ")
altura = float(input("¿Cuál es tu altura en metros? "))
peso = float(input("¿Cuál es tu peso en kg? "))

# Llamar a las funciones y mostrar resultados
imc = calcular_imc(peso, altura)
print(f"{nombre}, tu IMC es {imc:.2f}")