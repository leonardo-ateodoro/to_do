from classse_tarefa import Tarefa

tarefas = Tarefa ()

while True:
    print("""
            LISTA DE AFAZERES

            1- INSERIR TAREFA 
            2- LISTAR TAREFAS 
            3- MARCAR COMO CONCLUIDO 
            4- REMOVER TAREFA 
            0 - SAIR  
            
            """
        )

        
    opcao = int(input(" escolha uma das opções "))

    if opcao == 1:
        print ("voce escolheu a opção 1") 
        tarefas.adicionar_tarefa()


    if opcao == 2: 
        print ("voce escolheu a opção 2") 
        tarefas.listar_tarefa()

  
    if opcao == 3:
        print ("voce escolheu a opção 3")
        tarefas.  excluir_tarefa()


    if opcao == 4:
        print ("voce escolheu a opçãp 4 ")
        tarefas.concluir_tarefa()
        
    elif opcao ==  0: 
        print ("você esccolhrN        ")
        break
