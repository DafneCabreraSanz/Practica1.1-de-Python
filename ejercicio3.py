def presentar_persona(nombre="Usuario", edad=None, *aficiones):
    mensaje = f"{nombre if nombre else 'Usuario'} tiene {edad} años y le gusta:"
    for aficion in aficiones:
        mensaje += f" {aficion},"
    print(mensaje.rstrip(','))

presentar_persona("Ana", 25, "leer", "correr", "viajar")
presentar_persona("Luis", 30, "futbol")
presentar_persona("", 22, "videojuegos", "musica")
