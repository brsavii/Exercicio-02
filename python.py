class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True
    
    def exibirDetalhes(self):
        disponibilidade = "Disponível" if self.disponivel else "Indisponível"
        print(f"\n{'='*40}")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Status: {disponibilidade}")
        print(f"{'='*40}")

class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livrosEmprestados = []
    
    def emprestarLivro(self, livro):
        if livro.disponivel:
            livro.disponivel = False
            self.livrosEmprestados.append(livro)
            print(f"\n{self.nome} pegou o livro '{livro.titulo}' emprestado.")
        else:
            print(f"\nO livro '{livro.titulo}' não está disponível para {self.nome}.")
    
    def devolverLivro(self, livro):
        if livro in self.livrosEmprestados:
            livro.disponivel = True
            self.livrosEmprestados.remove(livro)
            print(f"\n{self.nome} devolveu o livro '{livro.titulo}'.")
        else:
            print(f"\n{self.nome} não tem o livro '{livro.titulo}' emprestado.")

class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []
    
    def adicionarLivro(self, livro):
        self.livros.append(livro)
        print(f"\nLivro '{livro.titulo}' adicionado à {self.nome}.")
    
    def exibirLivrosDisponiveis(self):
        print(f"\n{'='*40}")
        print(f"Livros disponíveis na {self.nome}:")
        print(f"{'='*40}")
        livros_disponiveis = False
        for livro in self.livros:
            if livro.disponivel:
                livro.exibirDetalhes()
                livros_disponiveis = True
        if not livros_disponiveis:
            print("\nNenhum livro disponível no momento.")
        print(f"{'='*40}")

biblioteca = Biblioteca("Biblioteca Central")

livro1 = Livro("Dom Casmurro", "Machado de Assis")
livro2 = Livro("O Primo Basílio", "José de Alencar")
livro3 = Livro("Memórias Póstumas de Brás Cubas", "Machado de Assis")

biblioteca.adicionarLivro(livro1)
biblioteca.adicionarLivro(livro2)
biblioteca.adicionarLivro(livro3)

biblioteca.exibirLivrosDisponiveis()

usuario1 = Usuario("João")
usuario2 = Usuario("Maria")

usuario1.emprestarLivro(livro1)
usuario2.emprestarLivro(livro2)

biblioteca.exibirLivrosDisponiveis()

usuario1.devolverLivro(livro1)
usuario2.devolverLivro(livro2)

biblioteca.exibirLivrosDisponiveis()
