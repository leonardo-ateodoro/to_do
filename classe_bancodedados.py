class banco_de_dados:

    def salvar_tarefas(self,lista_tarefas): 
        with open ("banco_de_dados.txt",  "w") as arquivo:
            for tarefa in lista_tarefas :
                arquivo. write (tarefa + "\n")
        print( " lista de tarefas salva com sucesso") 

    def recuperar_tarefas (self):
        lista = []
        with open ("banco_de_dados.txt", "r") as arquivo:
            for tarefa in arquivo: 
                lista.append(tarefa.strip())
        return lista 

