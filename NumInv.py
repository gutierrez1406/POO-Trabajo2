# Número invertido

numero = int(input('Escribe un número entero: '))

# Guardar el signo (positivo o negativo)
signo = -1 if numero < 0 else 1

# Convertir a positivo, invertir con cadenas y aplicar el signo de nuevo
invertido = int(str(abs(numero))[::-1]) * signo

print(f"El número invertido de {numero} es {invertido}")
