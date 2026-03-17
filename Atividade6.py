def valor_mais_proximo (lista, alvo):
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

    if inicio >= len(lista):
        return fim
    if fim < 0:
        return inicio
    
    if abs (lista[inicio] - alvo) < abs (lista[fim] - alvo):
        return inicio
    else:
        return fim
    
numeros = [1, 3, 5, 7, 9]
print (valor_mais_proximo(numeros, 6))