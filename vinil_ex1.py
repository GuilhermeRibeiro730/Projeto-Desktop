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
            print(vinil.nome, "-", qtd)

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




# TESTANDO CÓDIGO
vinil1 = Vinil("Fetch the bolt cutter", 150, "Fiona Apple", "Art Pop")
vinil2 = Vinil("The Beatles", 180, "The Beatles", "Rock")

estoque = Estoque()

estoque.adicionar_vinil(vinil1, 10)
estoque.adicionar_vinil(vinil2, 5)

print("=== ESTOQUE INICIAL ===")
estoque.mostrar_estoque()

cliente = Cliente("Guilherme", "gui@email.com")

pedido = cliente.fazer_pedido()

pedido.adicionar_item(vinil1, 2, estoque)
pedido.adicionar_item(vinil2, 1, estoque)

print("\nTotal do pedido:")
print(pedido.calcular_total())

pagamento = PagamentoPix()

pedido.finalizar_compra(pagamento, estoque)

print("\n=== ESTOQUE FINAL ===")
estoque.mostrar_estoque()