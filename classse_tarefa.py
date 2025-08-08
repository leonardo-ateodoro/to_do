class Tarefa:
    def __init__ (self): 
        self.lista_tarefas  = []

    def adicionar_tarefa (self):
        tarefa = input ( "qual tarefa voce deseja incluIR?")           
        self.lista_tarefas.append(tarefa )

    def listar_tarefa(self):
        cont= 0 
        for tarefa in self.lista_tarefas: 
            print (f"{cont} - {tarefa} ")
            cont += 1

    def excluir_tarefa (self):
       self.listar_tarefa()
       tarefa_excluir = int(input("Qual tarefa deseja excluir (escolha pelo numero )"))
       self.lista_tarefas.pop (tarefa_excluir)

    def concluir_tarefa (self): 
        self.listar_tarefa()
        tarefa_concluir = int(input("Qual tarefa deseja concluir (escolha pelo numero)"))
        self.lista_tarefas[tarefa_concluir] = self. lista_tarefas [tarefa_concluir] + "[CONCLUIDO]"