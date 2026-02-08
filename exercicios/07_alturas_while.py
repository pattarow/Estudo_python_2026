# Exercício 07: Alturas com While

soma = 0 # valor final

qtde_entradas = 1
while qtde_entradas <= 4:
    altura = input("Digite a altura: ")
    altura = float(altura)
    soma += altura
    qtde_entradas += 1

    print("Soma das alturas:", soma)