import sqlite3

class BancoDeDados:
    def __init__(self):
        self.conn = sqlite3.connect("loja.db")
        self.cursor = self.conn.cursor()
        self.criar_tabelas()

    def criar_tabelas(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS vinis(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            artista TEXT,
            genero TEXT,
            preco REAL,
            quantidade INTEGER
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_cliente TEXT,
            email_cliente TEXT,
            total REAL
        )
        """)

        self.conn.commit()

    def inserir_vinil(self, nome, artista, genero, preco, quantidade):
        self.cursor.execute("""
        INSERT INTO vinis(nome, artista, genero, preco, quantidade)
        VALUES (?, ?, ?, ?, ?)
        """, (nome, artista, genero, preco, quantidade))

        self.conn.commit()

    def listar_vinis(self):
        self.cursor.execute("""
        SELECT nome, artista, genero, preco, quantidade
        FROM vinis
        """)

        return self.cursor.fetchall()
    
    def atualizar_estoque(self, nome, quantidade):
        self.cursor.execute("""
        UPDATE vinis
        SET quantidade = quantidade - ?
        WHERE nome = ?
        """, (quantidade, nome))

        self.conn.commit()
    
    def salvar_pedido(self, nome, email, total):
        self.cursor.execute("""
        INSERT INTO pedidos(nome_cliente, email_cliente, total)
        VALUES (?, ?, ?)
        """, (nome, email, total))

        self.conn.commit()

    def buscar_vinis(self):
        self.cursor.execute("""
        SELECT nome, artista, genero, preco, quantidade
        FROM vinis
        """)

        return self.cursor.fetchall()
    
    def buscar_vinil_por_nome(self, nome):
        self.cursor.execute("""
        SELECT nome, artista, genero, preco, quantidade
        FROM vinis
        WHERE nome = ?
        """, (nome,))

        return self.cursor.fetchone()

    def buscar_vinil_por_indice(self, indice):
        self.cursor.execute("""
        SELECT nome, artista, genero, preco, quantidade
        FROM vinis
        """)

        vinis = self.cursor.fetchall()

        if 0 <= indice < len(vinis):
            return vinis[indice]

        return None

    def verificar_estoque(self, nome):
        self.cursor.execute("""
        SELECT quantidade
        FROM vinis
        WHERE nome = ?
        """, (nome,))

        resultado = self.cursor.fetchone()

        if resultado:
            return resultado[0]

        return 0

    def fechar(self):
        self.conn.close()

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
    def __init__(self, banco):
        self.banco = banco

    def adicionar_vinil(self, vinil, quantidade):
        self.banco.inserir_vinil(
            vinil.nome,
            vinil.artista,
            vinil.genero,
            vinil.preco,
            quantidade
        )

    def remover_vinil(self, vinil, quantidade):
        self.banco.atualizar_estoque(
            vinil.nome,
            quantidade
        )

    def mostrar_estoque(self):
        vinis = self.banco.listar_vinis()

        for nome, artista, genero, preco, quantidade in vinis:
            print(f"Nome: {nome}")
            print(f"Artista: {artista}")
            print(f"Gênero: {genero}")
            print(f"Preço: R$ {preco}")
            print(f"Quantidade: {quantidade}")
            print()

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
        if estoque.banco.verificar_estoque(vinil.nome) >= quantidade:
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

        estoque.banco.salvar_pedido(
            self.cliente.nome,
            self.cliente.email,
            total
        )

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

class Menu:
    def __init__(self, banco, estoque):
        self.banco = banco
        self.estoque = estoque
        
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
            print("6 - Cadastrar vinil")
            print("7 - Buscar vinil por nome")
            print("8 - Buscar vinil por índice")
            print("9 - Sair")

            escolha = input("ESCOLHA: ")

            if escolha == '1':
                nome = input("Nome: ")
                email = input("Email: ")

                cliente = Cliente(nome, email)

                print("Cliente cadastrado com sucesso!")

            elif escolha == '2':
                self.estoque.mostrar_estoque()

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

                    vinis = self.banco.buscar_vinis()

                    for i, vinil in enumerate(vinis, start=1):
                        print(f"{i} - {vinil[0]} ({vinil[4]} unidades)")

                    opcao = int(input("Escolha o número do vinil: "))
                    quantidade = int(input("Quantidade: "))

                    if opcao < 1 or opcao > len(vinis):
                        print("Opção inválida")
                        continue

                    dados_vinil = vinis[opcao - 1]

                    vinil_escolhido = Vinil(
                        dados_vinil[0],  # nome
                        dados_vinil[3],  # preco
                        dados_vinil[1],  # artista
                        dados_vinil[2]   # genero
                    )

                    pedido.adicionar_item(
                        vinil_escolhido,
                        quantidade,
                        self.estoque
                    )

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

                    pedido.finalizar_compra(pagamento, self.estoque)
                    pedido = None

            elif escolha == '6':
                nome = input("Nome do vinil: ")
                artista = input("Artista: ")
                genero = input("Gênero: ")
                preco = float(input("Preço: "))
                quantidade = int(input("Quantidade: "))

                self.banco.inserir_vinil(
                    nome,
                    artista,
                    genero,
                    preco,
                    quantidade
                )

                print("Vinil cadastrado com sucesso!")

            elif escolha == '7':
                nome = input("Nome do vinil: ")

                vinil = self.banco.buscar_vinil_por_nome(nome)

                if vinil:
                    print(f"Nome: {vinil[0]}")
                    print(f"Artista: {vinil[1]}")
                    print(f"Gênero: {vinil[2]}")
                    print(f"Preço: R$ {vinil[3]}")
                    print(f"Quantidade: {vinil[4]}")
                else:
                    print("Vinil não encontrado.")   

            elif escolha == '8':
                indice = int(input("Índice do vinil: ")) - 1

                vinil = self.banco.buscar_vinil_por_indice(indice)

                if vinil:
                    print(f"Nome: {vinil[0]}")
                    print(f"Artista: {vinil[1]}")
                    print(f"Gênero: {vinil[2]}")
                    print(f"Preço: R$ {vinil[3]}")
                    print(f"Quantidade: {vinil[4]}")
                else:
                    print("Índice inválido.") 

            elif escolha == '9':
                self.banco.fechar()
                print("Saindo...")
                break

            else:
                print("Opção inválida")

banco = BancoDeDados()
estoque = Estoque(banco)
menu = Menu(banco, estoque)
menu.executar()