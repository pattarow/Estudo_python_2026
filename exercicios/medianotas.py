
notas_total = 0
qtde_notas = 0
while True:
    notas = input("Digite a nota dos alunos (ou aperte Enter para finalizar): ")
    
    if notas == "":
        break
    notas = float(notas)
    notas_total += notas
    qtde_notas += 1

print("Soma das notas dos alunos:", notas_total)
media = notas_total / qtde_notas
print("Média das notas dos alunos:", media)