Sair = False

while Sair != True:
    print("Bem-vindo ao seu To-do List!")
    print("1 - Adicionar tarefa")
    print("2 - Listar Tarefas")
    print("3 - Marcar tarefa como concluída")
    print("4 - Remover tarefa")
    print("5 - Sair")
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        tarefa = input("Digite a tarefa que deseja adicionar: ")
        with open("tarefas.txt", "a") as arquivo:
            arquivo.write(tarefa + "\n")
        print("Tarefa adicionada com sucesso!")
    elif escolha == "2":
        print("Suas tarefas:")
        with open("tarefas.txt", "r") as arquivo:
            tarefas = arquivo.readlines()
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i}. {tarefa.strip()} ")
                print("---------------------" + "\n")
    elif escolha == "3":
        numero = int(input("Digite o número da tarefa que deseja marcar como concluída: ")) - 1
        with open("tarefas.txt", "r") as arquivo:
            tarefas = arquivo.readlines()
        if 0 <= numero < len(tarefas):
            tarefas[numero] = tarefas[numero].strip() + " - Concluída\n"
            with open("tarefas.txt", "w") as arquivo:
                arquivo.writelines(tarefas)
            print("Tarefa marcada como concluída!")
        else:
            print("Número de tarefa inválido.")
    elif escolha == "4":
        numero = int(input("Digite o número da tarefa que deseja remover: ")) - 1
        with open("tarefas.txt", "r") as arquivo:
            tarefas = arquivo.readlines()
        if 0 <= numero < len(tarefas):
            tarefas.pop(numero)
            with open("tarefas.txt", "w") as arquivo:
                arquivo.writelines(tarefas)
            print("Tarefa removida com sucesso!")
        else:
            print("Número de tarefa inválido.")
    elif escolha == "5":
        Sair = True
        print("Saindo do To-do List. Até mais!")