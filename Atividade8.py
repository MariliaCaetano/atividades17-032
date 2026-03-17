def busca_binaria_matriz (matriz, alvo):
    for i in range (len(matriz)):
        linha = matriz [i]
        inicio, fim = 0, len(linha) - 1

        while inicio <= fim:
            meio = (inicio + fim) // 2

            if linha [meio] == alvo:
                return (i, meio)
            elif linha [meio] < alvo:
               inicio = meio + 1
            else:
                fim = meio - 1

    return (-1, -1)

matriz = [
    [1, 4, 7, 10],
    [2, 5, 8, 12],
    [3, 6, 9, 15],
    [11, 13, 14, 16]
]
print (busca_binaria_matriz(matriz, 9))
print (busca_binaria_matriz(matriz, 20))