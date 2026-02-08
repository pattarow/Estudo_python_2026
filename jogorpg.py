# %% COMEÇO DA HISTORIA
print("""O sol se põe atrás das montanhas de Valdora, tingindo o céu de vermelho e dourado.  
Você é apenas um aprendiz, vivendo no pequeno vilarejo de Arvendale.  
As pessoas parecem inquietas: há rumores de que caçadores não voltaram da floresta,  
e estranhos símbolos começaram a aparecer gravados nas pedras próximas ao rio.""")  

input("Pressione Enter para continuar...")

print("""Naquela noite, o velho guardião Eldric bate à sua porta.  
"Precisamos de você", diz ele com voz grave.  
"Algo antigo desperta... e o destino do reino pode depender das suas escolhas.""")

input("Pressione Enter para continuar...")

# %% PRIMEIRA DECISÃO
print("\nO que você faz?")
print("1) Perguntar a Eldric o que ele sabe sobre os símbolos.")
print("2) Ignorar Eldric e ir para a cama, pensando que é apenas superstição.")
escolha1 = input("Digite 1 ou 2: ")

if escolha1 == "1":
    print("""
        Eldric suspira e começa a contar uma história antiga.
        "Há muito tempo, um poderoso artefato foi selado na floresta de Eldwood.
        Ele é a chave para um poder imenso, mas também para uma grande maldição.
        Os símbolos são um aviso de que algo ou alguém está tentando acessar esse artefato."
        """)
    input("Pressione Enter para continuar...")
elif escolha1 == "2":
    print("""
        Você decide que é melhor não se preocupar com histórias antigas e vai para a cama.
        Na manhã seguinte, você acorda com um barulho estranho vindo do lado de fora.
        Ao olhar pela janela, vê uma figura encapuzada desaparecendo na floresta.
        """)
    input("Pressione Enter para continuar...")
else:
    print("Opção inválida. O jogo termina aqui.")
    exit()

# %% SEGUNDA DECISÃO
