# %%

# Uma maneira de definir listas é utilizando colchetes []
idades = [28, 32, 15, 40, 17, 22, 67]
print(idades)

# %%
vitor = ["Vitor", "Pattaro", 26, "Vendedor", "Casado", "Brasileiro"]
print(vitor)

#Lista é igual um conjunto de elementos! Como um molho de chaves.

# %%
print(vitor[2]) # Acessando o elemento de índice 2 da lista vitor, que é a idade.

# %%
# Nacionalidade
print(vitor[5])

# %%
idades = [28, 32, 15, 40, 17, 22, 67, 99, 54]
print("Soma das Idades:", sum(idades))
print("Média das Idades:", sum(idades) / len(idades))  # lenght = comprimento de uma lista = len.
print("Menor idade:", min(idades))
print("Maior idade: ", max(idades))

# %%
vitor = ["Vitor Pattaro", 
        26,
        True,
        "Casado",
        "Vendedor",
        ["Estágiario", "Criação", "Vendas"],
        ["Eliana", "Duda", "Rodrigo"],
        [1000,1500,2000,2300,2700,2900]]


# %%
vitor[6][1]
Familia = vitor[6]
Mãe = Familia[0]
Namorada = Familia[1]
Pai = Familia[2]
print("Mãe:", Mãe)
print("Namorada:", Namorada)
print("Pai:", Pai)

# %%
tamanho = len(vitor)
pos = tamanho - 2 # = penultimo elemento da lista.
familia = vitor[pos]
print(familia)

# %%
print(vitor[-1]) # Acessa o último elemnto da lista.
print(vitor[-2]) # Acessa o penúltimo elemento da lista.
print(vitor[-3]) # Acessa o antepenúltimo elemento da lista.
# e assim por diante.

# %%
vitor[0:4] # Acessa do índice 0 ao índice 2 (3-1)]

#  %%
vitor[5][1:]

# %%
salarios = vitor[7]
print("Salários:", salarios)

salarios[::-1] # Inverte a ordem dos salários.
# vitor[start:stop:step] -> start = índice inicial, stop = índice final (não incluso), step = passo (pula elementos)
# [::2] -> Acessa todos os elementos da lista, pulando de 2 em 2.