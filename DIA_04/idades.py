# listas são mutáveis.
# %%
idades = []

while True:
    idade = input("Entre com a idade: ")
    if idade == "":
        break

    idades.append(int(idade))
print("Idades:", idades)

media = sum(idades) / len(idades)
minimo = min(idades)
maximo = max(idades)
qtde = len(idades)

print("Média:", media)
print("Mínimo:", minimo)
print("Máximo:", maximo)
print("Quantidade:", qtde)