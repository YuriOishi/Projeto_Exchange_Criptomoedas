import datetime
import random

# Inicialização de variáveis globais
now = datetime.datetime.now()

saldobtc = 0
saldoeth = 0
sladoripp = 0
saldoreal = 1000  # Inicializando o saldo em reais com R$ 1000

histtrans = []
print("-" * 65)
print("Olá, seja bem-vindo(a) à Exchange. Siga as instruções abaixo.")
print("-" * 65)

# Função para exibir dados do usuário
def dados():
    with open("dados_usuario.txt", "r") as file:
        for line in file:
            print(line.strip())

# Função para carregar dados do usuário
def carregar_dados_usuario(nome, senha):
    with open("dados_usuario.txt", "r") as file:
        usuario = {}
        for line in file:
            if "Nome:" in line:
                usuario["nome"] = line.split(": ")[1].strip()
            elif "Senha:" in line:
                usuario["senha"] = line.split(": ")[1].strip()
            elif "CPF:" in line:
                usuario["cpf"] = line.split(": ")[1].strip()
            if len(usuario) == 3:  # Nome, senha e CPF lidos
                if usuario["nome"] == nome and usuario["senha"] == senha:
                    return usuario
                usuario = {}  # Reinicia o dicionário para o próximo usuário
    return None

# Solicitar dados do usuário
while True:
    cadastro = input("Você já possui cadastro? (sim/não): ").strip().lower()
    print("-" * 65)
    if cadastro == "sim":
        nome = input("Digite seu nome: ")
        senha = input("Digite sua senha de 6 dígitos: ")
        usuario = carregar_dados_usuario(nome, senha)
        if usuario:
            print("-" * 65)
            print(f"Login bem sucedido, {nome}.")
            print("-" * 65)
            print("Aqui está o menu completo!")
            break
        else:
            print("Nome ou senha incorretos. Tente novamente.")
            continue
    elif cadastro in ["não", "nao"]:
        nome = input("Digite seu nome: ")
        while True:
            senha = input("Digite sua senha de 6 dígitos: ")
            if len(senha) != 6:
                print("Senha inválida. A senha deve ter exatamente 6 dígitos. Tente novamente.")
            else:
                break
        while True:
            cpf = input("Digite seu CPF (apenas números): ")
            if len(cpf) != 11:
                print("CPF inválido. O CPF deve conter exatamente 11 dígitos sem traços e pontos. Tente novamente.")
            else:
                break

        print("-" * 65)
        print("Cadastro realizado com sucesso. Aqui está o menu completo!")

        # Salvando os dados do usuário em um arquivo
        with open("dados_usuario.txt", "a") as file:  # Usar "a" para adicionar, não sobrescrever
            file.write(f"Nome: {nome}\n")
            file.write(f"Senha: {senha}\n")
            file.write(f"CPF: {cpf}\n")
            file.write(" ")
        break
    else:
        print("Opção inválida. Responda com 'sim' ou 'não'.")

# Função para consultar o extrato do investidor
def consultar_extrato():
    for transacao in histtrans:
        print(transacao)

    # Salvando o extrato em um arquivo de texto
    with open("extrato.txt", "a") as file:
        for transacao in histtrans:
            file.write(f"{transacao}\n")

# Função para registrar transações no extrato
def registrar_transacao(tipo, valor, moeda, cotacao):
    formatted_now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
    
    if moeda == 'BTC':
        taxa = txbtccompra if tipo == '+' else txbtcvenda
    elif moeda == 'ETH':
        taxa = txethcompra if tipo == '+' else txethvenda
    elif moeda == 'XRP':
        taxa = txrippcompra if tipo == '+' else txrippvenda
    else:
        taxa = 0.0
    
    taxa_str = f"{taxa:.2f}"
    transacao = f"{formatted_now} {tipo} {valor:.2f} {moeda} CT: {cotacao:.2f} TX: {taxa_str} REAL: {saldoreal:.2f} BTC: {saldobtc:.6f} ETH: {saldoeth:.6f} XRP: {sladoripp:.6f}"
    histtrans.append(transacao)

# Função para depositar em reais
def depositar():
    global saldoreal
    
    valdeposito = float(input("Digite o valor a ser depositado: "))
    
    if valdeposito <= 0:
        print("Valor inválido. O valor a ser depositado deve ser maior que zero.")
        return
    
    saldoreal += valdeposito
    registrar_transacao('+', valdeposito, 'REAL', 0.0)
    print(" ")
    print("Depósito em Reais realizado com sucesso.")
    print(" ")
    
    consultar_saldo()

# Função para sacar em reais
def sacar():
    global saldoreal
    
    valsaque = float(input("Digite o valor a ser sacado: "))
    
    if valsaque <= 0:
        print("Valor inválido. O valor a ser sacado deve ser maior que zero.")
        return
    
    if valsaque <= saldoreal:
        saldoreal -= valsaque
        registrar_transacao('-', valsaque, 'REAL', 0.0)
        print(" ")
        print("Saque em Reais realizado com sucesso.")
        print(" ")
    else:
        print(" ")
        print("Saldo insuficiente para realizar o saque.")
        print(" ")
    consultar_saldo()

def atualizar_cotacao():
    global ctbtc, cteth, ctripp
    
    # Gera variações aleatórias nas cotações
    variacaobtc = random.uniform(-0.05, 0.05)
    variacaoeth = random.uniform(-0.05, 0.05)
    variacaoripp = random.uniform(-0.05, 0.05)
    
    ctbtc *= (1 + variacaobtc)
    cteth *= (1 + variacaoeth)
    ctripp *= (1 + variacaoripp)
    
    print("Cotações atualizadas com sucesso.")
    print(" ")
    print(f"Bitcoin: {ctbtc:.2f}")
    print(f"Ethereum: {cteth:.2f}")
    print(f"Ripple: {ctripp:.2f}")

    # Salvando a atualização das cotações em um arquivo de texto
    with open("cotacao.txt", "a") as file:
        file.write(f"Data e Hora: {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Bitcoin: {ctbtc:.2f}\n")
        file.write(f"Ethereum: {cteth:.2f}\n")
        file.write(f"Ripple: {ctripp:.2f}\n")
        file.write("-" * 30 + "\n")

# Função para consultar saldo
def consultar_saldo():
    global saldoreal, saldobtc, saldoeth, sladoripp
    print("Seu saldo atual é:")
    print(f"Reais: {saldoreal:.2f}")
    print(f"Bitcoin: {saldobtc:.6f}")
    print(f"Ethereum: {saldoeth:.6f}")
    print(f"Ripple: {sladoripp:.6f}")

    # Salvando o saldo em um arquivo de texto
    with open("saldo.txt", "a") as file:
        file.write(f"Data e Hora: {now.strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Reais: {saldoreal:.2f}\n")
        file.write(f"Bitcoin: {saldobtc:.6f}\n")
        file.write(f"Ethereum: {saldoeth:.6f}\n")
        file.write(f"Ripple: {sladoripp:.6f}\n")
        file.write("-" * 30 + "\n")

# Cotações e taxas fixas para cada criptomoeda
ctbtc = 341660.08
txbtccompra = 0.02
txbtcvenda = 0.03

cteth = 15842.42
txethcompra = 0.01
txethvenda = 0.02

ctripp = 2.5
txrippcompra = 0.01
txrippvenda = 0.01

# Função para comprar criptomoeda
def comprar_criptomoeda():
    global saldoreal, saldobtc, saldoeth, sladoripp
    
    print("Escolha a criptomoeda para comprar:")
    print("1. Bitcoin")
    print("2. Ethereum")
    print("3. Ripple")
    escolhmoeda = int(input("Digite o número da opção desejada: "))
    
    valcompra = float(input("Digite o valor em reais de quantas criptomoeda deseja comprar: "))
    
    # Verifica se o saldo em reais é suficiente para a compra
    if valcompra > saldoreal:
        print(" ")
        print("Saldo insuficiente para realizar a compra.")
        print(" ")
    
    # Aplica as taxas de acordo com a criptomoeda escolhida
    if escolhmoeda == 1:  # Bitcoin
        taxa = valcompra * txbtccompra
        saldobtc += (valcompra - taxa) / ctbtc
        saldoreal -= valcompra
        registrar_transacao('+', valcompra, 'BTC', ctbtc)
        print(" ")
        print("Compra de Bitcoin realizada com sucesso.")
        print(" ")
    elif escolhmoeda == 2:  # Ethereum
        taxa = valcompra * txethcompra
        saldoeth += (valcompra - taxa) / cteth
        saldoreal -= valcompra
        registrar_transacao('+', valcompra, 'ETH', cteth)
        print(" ")
        print("Compra de Ethereum realizada com sucesso.")
        print(" ")
    elif escolhmoeda == 3:  # Ripple
        taxa = valcompra * txrippcompra
        sladoripp += (valcompra - taxa) / ctripp
        saldoreal -= valcompra
        registrar_transacao('+', valcompra, 'XRP', ctripp)
        print(" ")
        print("Compra de Ripple realizada com sucesso.")
        print(" ")
    else:
        print("Opção inválida.")
        return
    
    consultar_saldo()

# Função para vender criptomoeda
def vender_criptomoeda():
    global saldoreal, saldobtc, saldoeth, sladoripp
    
    print("Escolha a criptomoeda para vender:")
    print("1. Bitcoin")
    print("2. Ethereum")
    print("3. Ripple")
    escolhmoeda = int(input("Digite o número da opção desejada: "))
    
    qntdreais = float(input("Digite o valor em reais de quantas criptomoeda deseja vender? "))
    
    if qntdreais <= 0:
        print("Valor inválido. A quantidade de moedas a ser retirada deve ser maior que zero.")
        return
    
    # Aplica as taxas de acordo com a criptomoeda escolhida
    if escolhmoeda == 1:  # Bitcoin
        valor_venda = qntdreais / (1 - txbtcvenda)
        taxa = valor_venda * txbtcvenda
        if valor_venda > saldobtc * ctbtc:
            print(" ")
            print("Você não possui saldo suficiente em Bitcoin para realizar a venda.")
            print(" ")
            return
        saldobtc -= valor_venda / ctbtc
        saldoreal += qntdreais - taxa
        registrar_transacao('-', qntdreais, 'BTC', ctbtc)
        print(" ")
        print("Venda de Bitcoin realizada com sucesso.")
        print(" ")
    elif escolhmoeda == 2:  # Ethereum
        valor_venda = qntdreais / (1 - txethvenda)
        taxa = valor_venda * txethvenda
        if valor_venda > saldoeth * cteth:
            print("Você não possui saldo suficiente em Ethereum para realizar a venda.")
            return
        saldoeth -= valor_venda / cteth
        saldoreal += qntdreais - taxa
        registrar_transacao('-', qntdreais, 'ETH', cteth)
        print(" ")
        print("Venda de Ethereum realizada com sucesso.")
        print(" ")
    elif escolhmoeda == 3:  # Ripple
        valor_venda = qntdreais / (1 - txrippvenda)
        taxa = valor_venda * txrippvenda
        if valor_venda > sladoripp * ctripp:
            print(" ")
            print("Você não possui saldo suficiente em Ripple para realizar a venda.")
            print(" ")
            return
        sladoripp -= valor_venda / ctripp
        saldoreal += qntdreais - taxa
        registrar_transacao('-', qntdreais, 'XRP', ctripp)
        print(" ")
        print("Venda de Ripple realizada com sucesso.")
        print(" ")
    else:
        print(" ")
        print("Opção inválida.")
        print(" ")
        return
    
    consultar_saldo()

def sair():
    print("Saindo do programa...")

# Menu principal
while True:
    print("-" * 65)
    print("1. Consultar saldo")
    print("2. Consultar extrato")
    print("3. Depositar")
    print("4. Sacar")
    print("5. Comprar criptomoeda")
    print("6. Vender criptomoeda")
    print("7. Atualizar cotação")
    print("8. Sair")
    print("-" * 65)
    menu = int(input("Digite o número da opção desejada: "))
    print("-" * 65)
    
    if menu in [1, 2, 5, 6]:
        nome_verif = input("Digite seu nome: ")
        senha_verif = input("Digite sua senha de 6 dígitos: ")
        if nome_verif != nome or senha_verif != senha:
            print("Nome ou senha incorretos. Tente novamente.")
            continue
        else:
            print(" ")
            print("Dados válidos. Seguindo...")
            print("-" * 65)

    if menu == 1:
        consultar_saldo()
    elif menu == 2:
        print("Nome: ", nome)
        print("Senha: ", senha)
        print(' ')
        consultar_extrato()
    elif menu == 3:
        depositar()
    elif menu == 4:
        sacar()
    elif menu == 5:
        comprar_criptomoeda()
    elif menu == 6:
        vender_criptomoeda()
    elif menu == 7:
        atualizar_cotacao()
    elif menu == 8:
        sair()
        break
    else:
        print("Opção inválida. Tente novamente.")
