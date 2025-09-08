# Pirámide de asteriscos

# Pedir la altura de la pirámide
n = int(input("Escribe la altura de la pirámide: "))

# Construir la pirámide
for i in range(1, n + 1):
    espacios = " " * (n - i) # Espacios a la izquierda
    asteriscos = '*' * (2 * i - 1) # Asteriscos por fila
    print(espacios + asteriscos)
