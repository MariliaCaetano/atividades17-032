def ultima_ocorrencia (lista, alvo):
    inicio = 0
    fim = len(lista) - 1
    resultado = - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista [meio] == alvo:
            resultado = meio
            inicio = meio + 1
        elif lista [meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio -1

    return resultado

numeros = [1, 2, 2, 2, 3, 4]
print (ultima_ocorrencia(numeros, 2))