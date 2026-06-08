class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def exibir_info(self):
        print(f"Produto: {self.nome} - R$ {self.preco}")

class Vinil(Produto):
    def __init__(self, nome, preco, artista, genero):
        super().__init__(nome, preco)
        self.artista = artista
        self.genero = genero

    def exibir_info(self):
        print(f"Vinil: {self.nome} - {self.artista} - {self.genero} - R$ {self.preco}")

class Estoque:
    def __init__(self):
        self.estoque = {}

    def adicionar_vinil(self, vinil, quantidade):
        if vinil in self.estoque:
            self.estoque[vinil] += quantidade
        else:
            self.estoque[vinil] = quantidade

    def remover_vinil(self, vinil, quantidade):
        if vinil in self.estoque:
            if self.estoque[vinil] >= quantidade:
                self.estoque[vinil] -= quantidade

                if self.estoque[vinil] == 0:
                    del self.estoque[vinil]
            else:
                print("Quantidade insuficiente no estoque.")

    def mostrar_estoque(self):
        for vinil, qtd in self.estoque.items():
            vinil.exibir_info()
            print(f"Quantidade: {qtd}")
            print("-" * 50)

class Cliente:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def fazer_pedido(self):
        pedido = Pedido(self)
        print(f"Pedido criado para {self.nome}")
        return pedido

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.vinis = []
        self.total = 0
        
    def adicionar_item(self, vinil, quantidade, estoque):
        if vinil in estoque.estoque and estoque.estoque[vinil] >= quantidade:
            self.vinis.append((vinil, quantidade))
            print(f"{vinil.nome} foi adicionado ao pedido!")
        else:
            print("Estoque insuficiente para este pedido.")

    def calcular_total(self):
        self.total = 0
        for vinil, quantidade in self.vinis:
            self.total += vinil.preco * quantidade
        return self.total
        
    def finalizar_compra(self, pagamento, estoque):
        if not self.vinis:
            print("Pedido vazio.")
            return

        total = self.calcular_total()
        pagamento.processar_pagamento(total)

        for vinil, quantidade in self.vinis:
            estoque.remover_vinil(vinil, quantidade)

        print("Compra finalizada!")

class Pagamento:
    def processar_pagamento(self, valor):
        pass

class PagamentoPix(Pagamento):
    def processar_pagamento(self, valor):
        print(f"Pagamento via Pix de R$ {valor} realizado.")

class PagamentoCartao(Pagamento):
    def processar_pagamento(self, valor):
        print(f"Pagamento no cartão de R$ {valor} aprovado.")

# INICIALIZANDO VINIS NO ESTOQUE PARA TESTE

vinil1 = Vinil("Fetch the bolt cutter", 350, "Fiona Apple", "Art Pop")
vinil2 = Vinil("The Beatles", 380, "The Beatles", "Rock")
vinil3 = Vinil("The Rise and Fall of Ziggy Stardust and the Spiders from Mars", 380, "David Bowie", "Rock")
vinil4 = Vinil("Cartola", 360, "Cartola", "Samba")
vinil5 = Vinil("Songs in the key of Life", 380, "Stevie Wonder", "Soul")

estoque = Estoque()

estoque.adicionar_vinil(vinil1, 10)
estoque.adicionar_vinil(vinil2, 5)
estoque.adicionar_vinil(vinil3, 7)
estoque.adicionar_vinil(vinil4, 8)
estoque.adicionar_vinil(vinil5, 9)

class Menu:
    def executar(self):
        cliente = None
        pedido = None
        pagamento = None

        while True:
            print("=== MENU ===")
            print("1 - Cadastrar cliente")
            print("2 - Ver estoque")
            print("3 - Fazer pedido")
            print("4 - Adicionar item ao pedido")
            print("5 - Finalizar compra")
            print("6 - Sair")

            escolha = input("ESCOLHA: ")

            if escolha == '1':
                nome = input("Nome: ")
                email = input("Email: ")

                cliente = Cliente(nome, email)

            elif escolha == '2':
                estoque.mostrar_estoque()

            elif escolha == '3':
                if cliente is None:
                    print("Você precisa cadastrar um cliente.")
                elif pedido is not None:
                    print("Já existe um pedido em andamento.")
                else:
                    pedido = cliente.fazer_pedido()

            elif escolha == '4':
                if pedido is None:
                    print("Crie um pedido primeiro.")
                else:
                    print("\n=== ESTOQUE ===")

                    for i, vinil in enumerate(estoque.estoque, start=1):
                        print(f"{i} - {vinil.nome} ({estoque.estoque[vinil]} unidades)")

                    opcao = int(input("Escolha o número do vinil: "))
                    quantidade = int(input("Quantidade: "))

                    lista_vinis = list(estoque.estoque.keys())

                    if opcao < 1 or opcao > len(lista_vinis):
                        print("Opção inválida")
                        continue

                    vinil_escolhido = lista_vinis[opcao - 1]

                    pedido.adicionar_item(vinil_escolhido, quantidade, estoque)

            elif escolha == '5':
                if pedido is None:
                    print("Crie um pedido primeiro")
                else:
                    print(f"Total da compra: R$ {pedido.calcular_total()}")
                    print("Escolha uma opção de pagamento")
                    print("1 - Pix")
                    print("2 - Cartão")

                    opcao = input("Escolha: ")

                    if opcao == '1':
                        pagamento = PagamentoPix()

                    elif opcao == '2':
                        pagamento = PagamentoCartao()

                    else:
                        print("Opção inválida")
                        continue

                    pedido.finalizar_compra(pagamento, estoque)
                    pedido = None

            elif escolha == '6':
                print("Saindo...")
                break

            else:
                print("Opção inválida")

menu = Menu()
menu.executar()