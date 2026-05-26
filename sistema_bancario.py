
saldo = 0
extrato = []
opcao = -1
usuarios = [{

        "usuario": "rafael",
        "senha": "limarafa10",
        "saldo": 3800
    },
    
    {
        "usuario": "nathan",
        "senha": "nathanfiot",
        "saldo": 1500


    }
]

USUARIO_ADMIN = "admin"
SENHA_ADMIN = "senha1234"
tentativas = 0
limites_saques = 3
quantidade_saque = 0


                                                                                                                                                                                                                                                                    
print("=" * 62)
print("SISTEMA DO BANCO".center(62))
print("=" * 62)

while tentativas < 3:
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    if usuario == USUARIO_ADMIN and senha == SENHA_ADMIN:
        print("Login admin efetuado com sucesso!")
        break
    login_sucesso = False
    
    for usuarios_dados in usuarios:
        if (
            usuario == usuarios_dados["usuario"]
            and senha == usuarios_dados["senha"]

        ):
            saldo = usuarios_dados["saldo"]
            print("Login efetuado com suecesso!")
            login_sucesso = True
            break
    if login_sucesso:
        break
    print("Usuario ou senha incorretos!")
    tentativas += 1
    print(f"Faltam apenas {3 - tentativas} tentativas")
    if tentativas == 3:
        print("Usuario bloqueado")
        exit()

if usuario == USUARIO_ADMIN and senha == SENHA_ADMIN:
    while opcao != 0:
        print(" MENU ".center(62, "="))
        print()
        print("    [1]- Depositar")
        print("    [2]- Sacar")
        print("    [3]- Extrato")
        print("    [4]- Verificar usuarios")
        print("    [0]- Sair")
        print()
        print("=" * 62)
        print()
        opcao = int(input("Selecione a opção desejada: "))

        if opcao == 1:
            valor = float(input("Deposite o valor desejado: "))
            if valor > 0:
                saldo += valor
                extrato.append(f"[DEPOSITO] R$ {valor:.2f}")
                print("Deposito Realizado!")
            else:
                print("Valor Invalido.")
        elif opcao == 2:
            saque = float(input("DIgite o valor desejado para saque: "))
            if saldo >= saque and saque > 0:
                saldo -= saque
                extrato.append(f"[SAQUE] R$ {saque:.2f}")
                print("Realizando Saque . . .")
                print("Saque realizado com sucesso!")
            elif saldo < saque:
                print("Saldo insuficiente para saque.")
        elif opcao == 3:
            print(" EXTRATO ".center(62, "="))
            if extrato:
                for movimento in extrato:
                    print(movimento)
            else:
                print("Nenhuma movimentação.")
            print(f"Saldo Atual: R$ {saldo:.2f}")
            print("=" * 62) 
        elif opcao == 4:
            print(" LISTA DE USUARIOS ".center(62, "="))
            for usuario in usuarios:
                print(
                    f"Usuario: {usuario["usuario"]} | "
                    f"Senha: {usuario["senha"]}" 
                )
        elif opcao == 0:
            print("Saindo do sistema.")
        else:
            print("Opção Invalida.")

while opcao != 0:
    print(" MENU ".center(62, "="))
    print()
    print("    [1]- Depositar")
    print("    [2]- Sacar")
    print("    [3]- Extrato")
    print("    [0]- Sair")
    print()
    print("=" * 62)
    print("Obrigado por usar o nosso sistema ! ! !".center(62))
    print()
    
    opcao = int(input("Selecione a opção desejada: "))
    print()
    
    if opcao == 1:
        valor = float(input("Deposite o valor desejado: "))
        if valor > 0: 
            saldo += valor
            extrato.append(f"[DEPOSITO] R$ {valor:.2f}")
            print("Deposito Realizado!")
        else:
            print("Valor Invalido.")
    
    elif opcao == 2:

        if quantidade_saque >= limites_saques:
            print("Limite de saques diarios atingidos")
        else:
            saque = float(input("Digite o valor desejado para saque: "))
            if saldo >= saque and saque > 0:
                saldo -= saque
                quantidade_saque += 1
                extrato.append(f"[SAQUE] R$ {saque}")
                print("Sacando . . .")
                print("Saque Realizado ! ! !")
                print(f"Você tem somente {limites_saques - quantidade_saque} restantes")
            elif saldo < saque:
                print("Saldo insuficiente!")
    
    elif opcao == 3:
        print(" EXTRATO ".center(62, "="))
        if extrato:
            for movimento in extrato:
                print(movimento)
        else:
            print("Nenhuma movimentação.")
        print(f"Saldo atual: R$ {saldo:.2f}")
    elif opcao == 0:
        print("Saindo do sistema.")
    
    else:
        print("Opcão invalida.")