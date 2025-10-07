class Livro:
    def __init__(self, titulo, autor, exemplares_disponiveis):
        self.titulo = titulo
        self.autor = autor
        self._exemplares_disponiveis = exemplares_disponiveis  # Atributo protegido

    # Getter para exemplares_disponiveis
    @property
    def exemplares_disponiveis(self):
        return self._exemplares_disponiveis

    # Setter para exemplares_disponiveis
    @exemplares_disponiveis.setter
    def exemplares_disponiveis(self, valor):
        if valor < 0:
            print(f"Erro: Não é permitido definir exemplares negativos para '{self.titulo}'!")
        else:
            self._exemplares_disponiveis = valor

    # Exibe as informações do livro
    def informacoes(self):
        print(f"Livro: {self.titulo} | Autor: {self.autor} | Exemplares disponíveis: {self.exemplares_disponiveis}")

    # Método para emprestar livros
    def emprestar(self, qtd):
        if qtd > self.exemplares_disponiveis:
            print(f"Erro: Não há exemplares suficientes de '{self.titulo}'. Disponíveis: {self.exemplares_disponiveis}.")
        else:
            self.exemplares_disponiveis -= qtd
            print(f"{qtd} exemplar(es) de '{self.titulo}' emprestado(s). Restam {self.exemplares_disponiveis}.")

    # Método para devolver livros
    def devolver(self, qtd):
        self.exemplares_disponiveis += qtd
        print(f"{qtd} exemplar(es) de '{self.titulo}' devolvido(s). Agora há {self.exemplares_disponiveis} disponível(is).")


# ------------------------------
# EXEMPLO DE USO DO SISTEMA
# ------------------------------

# Criando dois livros
livro1 = Livro("Dom Casmurro", "Machado de Assis", 5)
livro2 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 3)

# Exibindo informações iniciais
print("\n--- INFORMAÇÕES INICIAIS ---")
livro1.informacoes()
livro2.informacoes()

# Empréstimos
print("\n--- EMPRÉSTIMOS ---")
livro1.emprestar(2)
livro2.emprestar(4)  # Não permitido, apenas 3 disponíveis

# Devoluções
print("\n--- DEVOLUÇÕES ---")
livro2.devolver(1)

# Tentativa de valor inválido
print("\n--- TENTATIVA DE ALTERAÇÃO INVÁLIDA ---")
livro1.exemplares_disponiveis = -10  # Setter impede

# Informações finais
print("\n--- INFORMAÇÕES FINAIS ---")
livro1.informacoes()
livro2.informacoes()
