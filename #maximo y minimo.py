#maximo y minimo
def maximo_manual(lista):
    maximo = lista[0]
    for num in lista[1:]:
        if num > maximo:
            maximo = num
    return maximo

def minimo_manual(lista):
    minimo = lista[0]
    for num in lista:
        if num < minimo:
            minimo = num
    return minimo

numeros = [5, 2, 8, 1, 9, 3, 7, 4]
print("Mayor (manual):", maximo_manual(numeros))
print("Menor (manual):", minimo_manual(numeros))