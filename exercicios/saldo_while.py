# Faça um programa que receba uma quantidade indefinida de valores correspondentes a saldo bancario, 
# mas quando o usuário apertar enter sem valor,
#  o programa deve parar de receber os valores e mostrar a soma total dos saldos bancarios digitados.

gasto_total = 0
while True:
    gasto = input("Digite o seu gasto bancário (ou aperte Enter para finalizar): ")
    
    if gasto == "":
        break
    gasto = float(gasto)
    gasto_total += gasto

print("Soma total dos gastos bancários:", gasto_total)