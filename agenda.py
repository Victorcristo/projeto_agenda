class Contato:
    def __init__(self, nome, telefone, email, favorito=False):
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.favorito = favorito

    def __str__(self):
        fav = '★' if self.favorito else ' '
        return f"[{fav}] Nome: {self.nome} | Tel: {self.telefone} | Email: {self.email}"

class Agenda:
    def __init__(self):
        self.contatos = []

    def adicionar(self, contato):
        self.contatos.append(contato)

    def listar(self, favoritos=False):
        contatos = self.contatos if not favoritos else [c for c in self.contatos if c.favorito]
        if not contatos:
            print("Nenhum contato encontrado.")
        for idx, contato in enumerate(contatos, 1):
            print(f"{idx}. {contato}")

    def editar(self, indice, nome=None, telefone=None, email=None):
        try:
            contato = self.contatos[indice]
            if nome: contato.nome = nome
            if telefone: contato.telefone = telefone
            if email: contato.email = email
            print("Contato atualizado com sucesso!")
        except IndexError:
            print("Índice inválido.")

    def deletar(self, indice):
        try:
            removido = self.contatos.pop(indice)
            print(f"Contato '{removido.nome}' removido.")
        except IndexError:
            print("Índice inválido.")

    def marcar_favorito(self, indice, favorito=True):
        try:
            self.contatos[indice].favorito = favorito
            estado = "favorito" if favorito else "não favorito"
            print(f"Contato marcado como {estado}.")
        except IndexError:
            print("Índice inválido.")
