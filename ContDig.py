# Contador de dígitos

num = int(input('Escribe un número entero: '))

# Contar la cantidad de dígitos:
# Se usa abs() para que funcione con números negativos
# La función len() devuelve la longitud (cantidad de elementos) de algo.
# En Python, la función str() convierte un dato a tipo cadena (string).
cantdig = len(str(abs(num)))

# Mostrar el resultado
print(f'El número {num} tiene {cantdig} dígitos.')
