# Desafio 3: Fila de Atendimento Universitário
# Estrutura utilizada: Fila (Queue) com lista — comportamento FIFO

fila = []       # Lista que simula a fila de atendimento
senha = 100     # Senha inicial — incrementa a cada aluno que entra

while True:
    print()
    print("=== SECRETARIA ACADÊMICA ===")
    print("[1] - Retirar senha")
    print("[2] - Chamar próximo aluno")
    print("[3] - Mostrar fila")
    print("[4] - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        nome = input("Nome do aluno: ").strip()
        if nome != "":
            fila.append(nome)       # append() adiciona no final da fila
            print(f"{nome} entrou na fila de atendimento.")
        else:
            print("Nome inválido. Tente novamente.")

    elif opcao == "2":
        if len(fila) > 0:
            atendido = fila.pop(0)  # pop(0) retira o primeiro da fila (FIFO)
            print(f"Chamando aluno: {atendido}")
        else:
            print("A fila está vazia.")

    elif opcao == "3":
        if len(fila) > 0:
            print("Fila atual:")
            for i in range(len(fila)):
                print(f"  {i + 1}º - {fila[i]}")
        else:
            print("A fila está vazia.")

    elif opcao == "4":
        print("Encerrando o sistema. Até logo!")
        break

    else:
        print("Opção inválida. Digite 1, 2, 3 ou 4.")
