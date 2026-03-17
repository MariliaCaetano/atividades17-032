def busca_nome_binaria (lista, alvo):
    inicio = 0
    fim = len(lista) - 1
    alvo = alvo.lower()

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista [meio].lower() == alvo:
            return meio
        elif lista [meio].lower() < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return - 1

nomes = ["Ana", "Carlos", "Joao", "Marina", "Pedro"]
print (busca_nome_binaria(nomes, "Marina"))