#SISTEMA DE MERCADO

codigos = []
nomes = []
precos = []
estoques = []
categorias = []
vendidos = []

historico_vendas = []
caixa = 0.0

carrinho_codigos = []
carrinho_quantidades = []

#login de acesso
USUARIO = "ulbra"
SENHA = "2026"

def salvardads():

    arquivoprodt = open("produtos.txt", "w", encoding="utf-8")

    for i in range(len(codigos)):

        linha = (
            str(codigos[i]) + ";" +
            nomes[i] + ";" +
            str(precos[i]) + ";" +
            str(estoques[i]) + ";" +
            categorias[i] + ";" +
            str(vendidos[i]) + "\n"
        )

        arquivoprodt.write(linha)

    arquivoprodt.close()

    arquivocaixa = open("caixa.txt", "w")
    arquivocaixa.write(str(caixa))
    arquivocaixa.close()

    arquivohistorico = open("historico.txt", "w", encoding="utf-8")

    for venda in historico_vendas:
        arquivohistorico.write(venda + "\n")

    arquivohistorico.close()

def carregardads():

    global caixa

    try:

        arquivo_produtos = open("produtos.txt", "r", encoding="utf-8")

        for linha in arquivo_produtos.readlines():

            dados = linha.strip().split(";")

            codigos.append(int(dados[0]))
            nomes.append(dados[1])
            precos.append(float(dados[2]))
            estoques.append(int(dados[3]))
            categorias.append(dados[4])
            vendidos.append(int(dados[5]))

        arquivo_produtos.close()

    except:
        pass

    try:

        arquivo_caixa = open("caixa.txt", "r")

        valor = arquivo_caixa.read()

        if valor != "":
            caixa = float(valor)

        arquivo_caixa.close()

    except:
        pass

    try:

        arquivo_historico = open("historico.txt", "r", encoding="utf-8")

        for linha in arquivo_historico.readlines():
            historico_vendas.append(linha.strip())

        arquivo_historico.close()

    except:
        pass

def fazlogin():

    print("Login")

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == USUARIO and senha == SENHA:

        print("\n Está aceito o seu login")
        return True

    else:

        print("\nUsuário ou senha incorretos!")
        return False

def mostrarprodt(indice):

    print("\n------------------------------")
    print("Código:", codigos[indice])
    print("Nome:", nomes[indice])
    print("Preço: R$", precos[indice])
    print("Estoque:", estoques[indice])
    print("Categoria:", categorias[indice])
    print("Total vendido:", vendidos[indice])


def cadastrarprodt():
    print('\n Cadastro de Produtos')

    cod= int(input('Digite o código do produto: '))
    
    if cod in codigos:
        print('O código já existe')
        return
    if cod <= 0:
        print('o código deve ser positivo')
        return
    
    nome= input('Digite o nome do produto: ')
    if nome == '':
        print('não pode estar vazio')
        return
    
    preço= float(input('Digite o preço do produto: '))
    if preço <= 0:
        print('o preço tem que ser maior que 0')
        return
    
    estoq= int(input('Digite o estoque: '))
    if estoq < 0:
        print('estoque nao pode ser negativo')
        return
    
    ctgoria= input('Digite a categortia que necessita: ')
    if ctgoria == "":
        print('categoria não pode estar vazia')
        return
    
    codigos.append(cod)
    nomes.append(nome)
    precos.append(preço)
    estoques.append(estoq)
    categorias.append(ctgoria)
    vendidos.append(0)
    
    print('Produto incluído corretamente')

def listarprodt():
    print("LISTAR PRODUTOS")


    if len(codigos) == 0:
        print("Nenhum produto cadastrado!")
        return

    print("1= Mostrar todos")
    print("2= Filtrar por categoria")
    print("3= Apenas produtos com estoque")
    print("4= Filtrar por faixa de preço")
    print("5= Ordenar por preço crescente")
    print("6= Ordenar por preço decrescente")

    opcao = input("Escolha uma opção: ")


    if opcao == "1":

        for i in range(len(codigos)):
            mostrarprodt(i)


    elif opcao == "2":

        categoria = input("Digite a categoria: ")

        encontrou = False

        for i in range(len(categorias)):

            if categorias[i].lower() == categoria.lower():

                mostrarprodt(i)
                encontrou = True

        if encontrou == False:
            print("Nenhum produto encontrado!")


    elif opcao == "3":

        for i in range(len(estoques)):

            if estoques[i] > 0:
                mostrarprodt(i)


    elif opcao == "4":

        minimo = float(input("Preço mínimo: "))
        maximo = float(input("Preço máximo: "))

        for i in range(len(precos)):

            if precos[i] >= minimo and precos[i] <= maximo:
                mostrarprodt(i)

    elif opcao == "5":

        indices = []

        for i in range(len(precos)):
            indices.append(i)

        for i in range(len(indices)):

            for j in range(i + 1, len(indices)):

                if precos[indices[i]] > precos[indices[j]]:

                    temp = indices[i]
                    indices[i] = indices[j]
                    indices[j] = temp

        for indice in indices:
            mostrarprodt(indice)

    elif opcao == "6":

        indices = []

        for i in range(len(precos)):
            indices.append(i)

        for i in range(len(indices)):

            for j in range(i + 1, len(indices)):

                if precos[indices[i]] < precos[indices[j]]:

                    temp = indices[i]
                    indices[i] = indices[j]
                    indices[j] = temp

        for indice in indices:
            mostrarprodt(indice)

    else:
        print("Opção inválida!")

def buscarprodt():
    print("Buscar Produto")

    busca = input("Digite o nome ou código: ")

    encontrou = False

    for i in range(len(codigos)):

        if busca == str(codigos[i]) or busca.lower() in nomes[i].lower():

            mostrarprodt(i)
            encontrou = True

    if encontrou == False:
        print("Produto não encontrado!")

def adicionarcarrinho():
    print("Adicionar ao Carrinho")

    try:
        codigo = int(input("Digite o código do produto: "))

    except:
        print("Código inválido!")
        return

    if codigo not in codigos:
        print("Produto não encontrado!")
        return

    indice_produto = codigos.index(codigo)

    try:

        quantidade = int(input("Digite a quantidade: "))

        if quantidade <= 0:
            print("Quantidade inválida!")
            return

    except:
        print("Quantidade inválida!")
        return

    if quantidade > estoques[indice_produto]:
        print("Quantidade maior que o estoque disponível!")
        return

#se o produto estar no carrinho
    if codigo in carrinho_codigos:

        posicao = carrinho_codigos.index(codigo)

        nova_quantidade = carrinho_quantidades[posicao] + quantidade

        if nova_quantidade > estoques[indice_produto]:

            print("Estoque insuficiente!")
            return

        carrinho_quantidades[posicao] = nova_quantidade

    else:

        carrinho_codigos.append(codigo)
        carrinho_quantidades.append(quantidade)

    print("Produto adicionado ao carrinho!")

def removercarrinho():
    print("Remover do Carrinho")

    if len(carrinho_codigos) == 0:
        print("O carrinho está vazio!")
        return

    try:
        codigo = int(input("Digite o código do produto: "))

    except:
        print("Código incorreto!")
        return

    if codigo not in carrinho_codigos:
        print("Não está no seu carrinho esse produto")
        return

    indice = carrinho_codigos.index(codigo)

    carrinho_codigos.pop(indice)
    carrinho_quantidades.pop(indice)

    print("Produto removido do carrinho!")

def mostracarrinho():
    print("CARRINHO")


    if len(carrinho_codigos) == 0:
        print("Carrinho vazio!")
        return 0

    total = 0

    for i in range(len(carrinho_codigos)):

        codigo = carrinho_codigos[i]
        quantidade = carrinho_quantidades[i]

        indice_produto = codigos.index(codigo)

        subtotal = precos[indice_produto] * quantidade

        total += subtotal

        print("\nProduto:", nomes[indice_produto])
        print("Quantidade:", quantidade)
        print("Subtotal: R$", subtotal)

    print("\nTOTAL PARCIAL: R$", total)

    return total

def finalizar_compra():

    global caixa
    print("Finalizar a Compra")


    subtotal = mostracarrinho()

    if subtotal == 0:
        return

    desconto = 0
    taxa = 5
    imposto = subtotal * 0.04

    cupom = input("\nDigite um cupom (ou ENTER): ")

    if cupom == "DESC10":

        if subtotal >= 50:

            desconto = subtotal * 0.10
            print("Cupom aplicado!")

        else:
            print("Subtotal insuficiente para o cupom!")

    elif cupom == "FRETEGRATIS":

        taxa = 0
        print("Frete grátis aplicado!")

    elif cupom != "":
        print("Cupom inválido!")

    total_final = subtotal + taxa + imposto - desconto

    print("\n==============================")
    print("Subtotal: R$", subtotal)
    print("Imposto: R$", round(imposto, 2))
    print("Taxa fixa: R$", taxa)
    print("Desconto: R$", round(desconto, 2))
    print("TOTAL FINAL: R$", round(total_final, 2))
    print("==============================")

    print("\n1 - Dinheiro")
    print("2 - Cartão")

    pagamento = input("Escolha a forma de pagamento: ")

    forma_pagamento = ""

    if pagamento == "1":

        forma_pagamento = "Dinheiro"

        valor_pago = float(input("Digite o valor pago: R$ "))

        if valor_pago < total_final:
            print("Valor insuficiente!")
            return

        troco = valor_pago - total_final

        print("Troco: R$", round(troco, 2))

    elif pagamento == "2":

        forma_pagamento = "Cartão"

    else:

        print(" pagamento inválido")
        return

    confirmar = input("\nConfirmar compra? (s/n): ")

    if confirmar.lower() != "s":

        print("Compra cancelada!")
        return

    resumo_itens = ""
    quantidade_total = 0

    for i in range(len(carrinho_codigos)):

        codigo = carrinho_codigos[i]
        quantidade = carrinho_quantidades[i]

        indice_produto = codigos.index(codigo)

        estoques[indice_produto] -= quantidade
        vendidos[indice_produto] += quantidade

        quantidade_total += quantidade

        resumo_itens += nomes[indice_produto] + " x" + str(quantidade) + " | "

    caixa += total_final

    resumo_venda = (
        "Total: R$ " + str(round(total_final, 2)) +
        " | Quantidade de itens: " + str(quantidade_total) +
        " | Pagamento: " + forma_pagamento +
        " | Produtos: " + resumo_itens
    )

    historico_vendas.append(resumo_venda)

    carrinho_codigos.clear()
    carrinho_quantidades.clear()

    salvardads()

    print("\nCompra finalizada com sucesso!")

def reporestoque():

    print("Repor Estoque")
    try:
        codigo = int(input("Digite o código do produto: "))

    except:
        print("Código inválido!")
        return

    if codigo not in codigos:
        print("Produto não encontrado!")
        return

    indice = codigos.index(codigo)

    quantidade = int(input("Quantidade para adicionar: "))

    if quantidade <= 0:
        print("Quantidade inválida!")
        return

    estoques[indice] += quantidade

    salvardads()

    print("Estoque atualizado com sucesso!")

def relatorios():

    print("Relatórios")

    print("Faturamento total: R$", round(caixa, 2))

    if len(codigos) == 0:
        return


    maior_venda = vendidos[0]
    indice_mais_vendido = 0

    for i in range(len(vendidos)):

        if vendidos[i] > maior_venda:

            maior_venda = vendidos[i]
            indice_mais_vendido = i

    print("Produto mais vendido:",
        nomes[indice_mais_vendido],
        "-",
        maior_venda)

    menor_estoque = estoques[0]
    indice_menor_estoque = 0

    for i in range(len(estoques)):

        if estoques[i] < menor_estoque:

            menor_estoque = estoques[i]
            indice_menor_estoque = i

    print("Produto com menor estoque:",
        nomes[indice_menor_estoque],
        "-",
        menor_estoque)


    categorias_unicas = []
    vendas_por_categoria = []

    for i in range(len(categorias)):

        categoria = categorias[i]

        if categoria not in categorias_unicas:

            categorias_unicas.append(categoria)
            vendas_por_categoria.append(vendidos[i])

        else:

            posicao = categorias_unicas.index(categoria)
            vendas_por_categoria[posicao] += vendidos[i]

    maior_categoria = 0
    indice_categoria = 0

    for i in range(len(vendas_por_categoria)):

        if vendas_por_categoria[i] > maior_categoria:

            maior_categoria = vendas_por_categoria[i]
            indice_categoria = i

    if len(categorias_unicas) > 0:

        print("Categoria mais vendida:",
            categorias_unicas[indice_categoria],
            "-",
            maior_categoria)


    soma_vendas = 0

    for venda in historico_vendas:

        partes = venda.split("|")

        valor = partes[0].replace("Total: R$ ", "")

        soma_vendas += float(valor)

    if len(historico_vendas) > 0:

        ticket_medio = soma_vendas / len(historico_vendas)

        print("Ticket médio: R$", round(ticket_medio, 2))

def mostrahistorico():
    print('Histórico das Vendas')

    if len(historico_vendas) == 0:
        print('Nenhuma venda registrada')
        return

    quantidade = int(input('Quantas vendas deseja mostrar?  '))

    inicio = len(historico_vendas) - quantidade

    if inicio < 0:
        inicio = 0

    for i in range(inicio, len(historico_vendas)):

        print("\n------------------------------")
        print(historico_vendas[i])

def realizardevolução():

    global caixa
    print('Devolução')

    if len(historico_vendas) == 0:
        print('Nenhuma venda encontrada')
        return

    for i in range(len(historico_vendas)):

        print(i, "-", historico_vendas[i])

    indice = int(input('\nEscolha o número da venda: '))

    if indice < 0 or indice >= len(historico_vendas):

        print('Venda não aceita')
        return

    venda = historico_vendas[indice]

    partes = venda.split("|")

    valor = float(partes[0].replace("Total: R$ ", ""))

    caixa = valor

    historico_vendas.pop(indice)

    salvardads()
    print("Devolução realizada com sucesso!")


def menuprincipal():

    carregardads()

    while True:

        print("SISTEMA DE MERCADO")

        print("1=  Cadastrar produto")
        print("2=  Listar produtos")
        print("3=  Buscar produto")
        print("4=  Adicionar ao carrinho")
        print("5=  Remover do carrinho")
        print("6=  Mostrar carrinho")
        print("7=  Finalizar compra")
        print("8=  Repor estoque")
        print("9=  Relatórios")
        print("10=  Histórico de vendas")
        print("11=  Devolução")
        print("0=  Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":

            if fazlogin():
                cadastrarprodt()

        elif opcao == "2":
            listarprodt()

        elif opcao == "3":
            buscarprodt()

        elif opcao == "4":
            adicionarcarrinho()

        elif opcao == "5":
            removercarrinho()

        elif opcao == "6":
            mostracarrinho()

        elif opcao == "7":
            finalizar_compra()

        elif opcao == "8":

            if fazlogin():
                reporestoque()

        elif opcao == "9":
            relatorios()

        elif opcao == "10":
            mostrahistorico()

        elif opcao == "11":
            realizardevolução()

        elif opcao == "0":

            salvardads()

            print("\nSistema encerrado com sucesso!")
            break

        else:
            print("Opção inválida!")



menuprincipal()
