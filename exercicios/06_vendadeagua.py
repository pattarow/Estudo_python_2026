
texto = """Escolha a sua bebida para comprar:
(1) Agua Mineral natural - R$ 2,00
(2) Agua Mineral com gas - R$ 2,50
(3) Agua de Coco - R$ 4,00
(4) Coca-Cola Zero - R$ 5,50
"""

opcao = input(texto)
valor_item = 0
if opcao == "1":
    valor_item = 2.00
elif opcao == "2":
    valor_item = 2.50
elif opcao == "3":
    valor_item = 4.00
elif opcao == "4":
    valor_item = 5.50
else:
    print("Opção inválida")
    exit()

qtde = int(input("Quantas unidades deseja comprar? "))
valor_total = valor_item * qtde
print("Valor total = R$", valor_total)