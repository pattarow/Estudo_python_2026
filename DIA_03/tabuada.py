# %%
numero = 2
count = 1


while count <= 100:
    print(numero, "x", count, "=", numero * count)
    count += 1 # count += 1 é a mesma coisa que count = count + 1

# %% divisiveis
count = 4
while count <= 100:
    resto = count % 4
    if resto == 0:
        print(count, "é divisível por 4")
    count += 1
# %%

