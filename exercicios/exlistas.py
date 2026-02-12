# Escreva um programa que receba uma lista de numeros
#do usuario e conte quantas vezes um numero 
# especifico aparece na lista.
# Solicite ao usuario um numero e exiba a contagem.

# %%
lista = [1,2,2,3,4,4,5,5,5,7,8,9,9,9,9]

numero = (input("Entre com um numero: "))
numero = int(numero)

contador = 0
for i in lista:
    if i == numero:
        contador += 1

print("Quantidade de", numero, ":", contador)