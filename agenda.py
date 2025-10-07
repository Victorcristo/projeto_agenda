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

def menu():
    print("\n--- Agenda de Contatos ---")
    print("1. Adicionar contato")
    print("2. Listar contatos")
    print("3. Editar contato")
    print("4. Deletar contato")
    print("5. Marcar/desmarcar favorito")
    print("6. Listar favoritos")
    print("0. Sair")

def main():
    agenda = Agenda()
    while True:
        menu()
        escolha = input("Escolha uma opção: ")
        if escolha == '1':
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            favorito = input("Favorito? (s/n): ").lower() == 's'
            agenda.adicionar(Contato(nome, telefone, email, favorito))
            print("Contato adicionado!")
        elif escolha == '2':
            agenda.listar()
        elif escolha == '3':
            agenda.listar()
            idx = int(input("Digite o número do contato para editar: ")) - 1
            nome = input("Novo nome (deixe vazio para manter): ")
            telefone = input("Novo telefone (deixe vazio para manter): ")
            email = input("Novo email (deixe vazio para manter): ")
            agenda.editar(idx, nome or None, telefone or None, email or None)
        elif escolha == '4':
            agenda.listar()
            idx = int(input("Digite o número do contato para deletar: ")) - 1
            agenda.deletar(idx)
        elif escolha == '5':
            agenda.listar()
            idx = int(input("Digite o número do contato: ")) - 1
            atual = agenda.contatos[idx].favorito if 0 <= idx < len(agenda.contatos) else False
            agenda.marcar_favorito(idx, not atual)
        elif escolha == '6':
            agenda.listar(favoritos=True)
        elif escolha == '0':
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()