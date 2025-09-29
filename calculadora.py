import sys
import emoji

def mostrar_ayuda():
    print("Uso: python calculadora.py <num1> <operador> <num2>")
    print("Ejemplos:")
    print("  python calculadora.py 5 + 3")
    print("  python calculadora.py 10 * 4")

def main():
    if len(sys.argv) != 4:
        mostrar_ayuda()
        sys.exit(1)

    try:
        num1 = float(sys.argv[1])
        operador = sys.argv[2]
        num2 = float(sys.argv[3])
    except ValueError:
        print(emoji.emojize("⚠️ Los números deben ser valores numéricos.", language="alias"))
        mostrar_ayuda()
        sys.exit(1)

    if operador == "+":
        resultado = num1 + num2
        simbolo = emoji.emojize(":heavy_plus_sign:", language="alias")
    elif operador == "-":
        resultado = num1 - num2
        simbolo = emoji.emojize(":heavy_minus_sign:", language="alias")
    elif operador == "*":
        resultado = num1 * num2
        simbolo = emoji.emojize(":heavy_multiplication_x:", language="alias")
    elif operador == "/":
        if num2 == 0:
            print(emoji.emojize("⚠️ No se puede dividir entre cero.", language="alias"))
            sys.exit(1)
        resultado = num1 / num2
        simbolo = emoji.emojize(":heavy_division_sign:", language="alias")
    else:
        print(emoji.emojize(f"⚠️ Operador '{operador}' no reconocido. Usa +, -, * o /.", language="alias"))
        sys.exit(1)

    print(emoji.emojize(f"Resultado: {num1} {operador} {num2} = {resultado} {simbolo}", language="alias"))

if __name__ == "__main__":
    main()