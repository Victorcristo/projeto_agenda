class Contato:
    def __init__(self, nome, telefone, email, favorito=False):
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.favorito = favorito

    def __str__(self):
        fav = '★' if self.favorito else ' '
        return f"[{fav}] Nome: {self.nome} | Tel: {self.telefone} | Email: {self.email}"