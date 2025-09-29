entrada = input("Introduce una lista de números separados por coma: ")
numeros = [int(x.strip()) for x in entrada.split(",")]

suma = sum(numeros)
promedio = sum(numeros) / len(numeros)
maximo = max(numeros)
minimo = min(numeros)

print(f"La suma es {suma}, el promedio es {promedio}, el máximo {maximo}, el mínimo {minimo}")