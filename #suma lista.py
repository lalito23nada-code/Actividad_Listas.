#suma lista
def sumar_lista(lista):
    suma = 0
    for num in lista:
        suma += num
    return suma

numeros = [10, 20, 30, 40, 50]
total = sumar_lista(numeros)
total_sum = sum(numeros)

print("Suma con bucle:", total)
print("Suma con sum():", total_sum)