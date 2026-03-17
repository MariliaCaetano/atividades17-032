def busca_insercao (lista, alvo):
    inicio = 0
    fim = len(lista) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista [meio] == alvo:
            return meio
        elif lista [meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return inicio

numeros = [1, 3, 5, 7, 9]
print (busca_insercao(numeros, 6))