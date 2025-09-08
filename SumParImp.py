# Suma de pares e impares

n = int(input('Escribe un número entero positivo: '))

# Inicializar acumuladores
sumpar = 0
sumimp = 0

# Recorrer los números del 1 al n
for e in range(1, n + 1):
    if e % 2 == 0:
        suma_pares += e
    else:
        suma_impares += e

# Mostrar resultados
print(f"Suma de pares hasta {n}: {sumpar}")
print(f"Suma de impares hasta {n}: {sumimp}")
