import sys

def main():
    # sys.argv es una lista con los argumentos de la línea de comandos
    # El primer elemento (posición 0) es siempre el nombre del archivo
    print("Argumentos recibidos:", sys.argv)

    # Esperamos: nombre, edad, ciudad
    if len(sys.argv) > 3:
        nombre = sys.argv[1]
        edad = sys.argv[2]
        ciudad = sys.argv[3]
        print(f"Hola, {nombre} 👋. Tienes {edad} años y vives en {ciudad}.")
    else:
        print("Faltan argumentos. Uso: python main.py <nombre> <edad> <ciudad>")

if __name__ == "__main__":
    main()