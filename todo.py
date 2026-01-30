# todo.py - Minha primeira lista de tarefas!

tarefas = []

def adicionar_tarefa():
    tarefa = input("Digite a tarefa: ")
    tarefas.append(tarefa)
    print(f"Tarefa '{tarefa}' adicionada!")

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa ainda.")
    else:
        print("\nSuas tarefas:")
        for i, t in enumerate(tarefas, 1):
            print(f"{i}. {t}")

def menu():
    while True:
        print("\n--- To-Do List ---")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            print("Tchau!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()