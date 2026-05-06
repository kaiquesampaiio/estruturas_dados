# Desafio 2: Editor de Texto com Opção de Desfazer
# Estrutura utilizada: Pilha (Stack) com lista — comportamento LIFO

pilha = []  # A lista funciona como pilha

while True:
    print()
    print("=== EDITOR DE TEXTO ===")
    print("[1] - Digitar palavra")
    print("[2] - Desfazer última palavra")
    print("[3] - Mostrar texto")
    print("[4] - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        palavra = input("Digite uma palavra: ").strip()
        if palavra != "":
            pilha.append(palavra)   # append() empilha no topo
            print(f"Palavra adicionada: {palavra}")
        else:
            print("Nenhuma palavra digitada.")

    elif opcao == "2":
        if len(pilha) > 0:
            removida = pilha.pop()  # pop() retira do topo (LIFO)
            print(f"Palavra removida: {removida}")
        else:
            print("Nada para desfazer. A pilha está vazia.")

    elif opcao == "3":
        if len(pilha) > 0:
            texto_atual = " ".join(pilha)
            print(f"Texto atual: {texto_atual}")
        else:
            print("O editor está vazio.")

    elif opcao == "4":
        print("Encerrando o editor. Até logo!")
        break

    else:
        print("Opção inválida. Digite 1, 2, 3 ou 4.")
