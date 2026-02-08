
valor_total = 0

while True:
    valor = input("Digite o valor do item (ou aperte Enter para finalizar): ")
    
    if valor == "":
        break
    valor = float(valor)
    valor_total += valor

print("Valor total a pagar na caixa registradora:", valor_total)

forma_pagamento = input("Digite a forma de pagamento (crédito/dinheiro): ")
if forma_pagamento == "dinheiro":
    pagamento = 0
    while pagamento < valor_total:
        pagamento = float(input("Digite o valor em dinheiro que você irá pagar: R$"))
        if pagamento < valor_total:
            print("Valor inválido. Por favor, digite um valor maior ou igual ao valor total.")
        elif pagamento > valor_total:
             print("Troco a ser devolvido: R$", pagamento - valor_total)
else:
        print("Pagamento realizado no crédito com sucesso. Sem troco.")

    