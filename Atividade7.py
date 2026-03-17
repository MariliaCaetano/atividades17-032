def contar_menores (lista, alvo):
    inicio = 0
    fim = len(lista) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista [meio] <alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return inicio

numeros = [1, 2, 2, 3, 5, 7]
print (contar_menores(numeros, 4))