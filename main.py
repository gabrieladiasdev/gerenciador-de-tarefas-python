tarefas = []


def adicionar_tarefa():
    tarefa = input("Digite a tarefa: ")

    tarefas.append({
        "nome": tarefa,
        "concluida": False
    })

    print(f"Tarefa adicionada: {tarefa}")


def listar_tarefas():
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return

    print("\n=== SUAS TAREFAS ===")

    for i, tarefa in enumerate(tarefas, start=1):

        if tarefa["concluida"]:
            print(f"{i} - {tarefa['nome']} (CONCLUÍDA)")
        else:
            print(f"{i} - {tarefa['nome']}")


def concluir_tarefa():
    listar_tarefas()

    if len(tarefas) == 0:
        return

    try:
        numero = int(input("Digite o número da tarefa que deseja concluir: "))

        if numero >= 1 and numero <= len(tarefas):
            tarefas[numero - 1]["concluida"] = True
            print("Tarefa concluída!")
        else:
            print("Número de tarefa inválido.")

    except ValueError:
        print("Digite apenas um número.")

def remover_tarefa():
    listar_tarefas()

    if len(tarefas) == 0:
        return

    try:
        numero = int(
            input("Digite o número da tarefa que deseja remover: ")
        )

        if numero >= 1 and numero <= len(tarefas):
            tarefa_removida = tarefas.pop(numero - 1)

            print(f"Tarefa removida: {tarefa_removida['nome']}")

        else:
            print("Número de tarefa inválido.")

    except ValueError:
        print("Digite apenas um número.")


while True:

    print("\n1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa()

    elif opcao == "2":
        listar_tarefas()

    elif opcao == "3":
        concluir_tarefa()

    elif opcao == "4":
        remover_tarefa()

    elif opcao == "5":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida. Tente novamente.")