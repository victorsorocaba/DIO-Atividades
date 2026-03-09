from datetime import datetime
import re
import textwrap


def menu():
    menu = """\n
    ================ MENU ================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova conta
    [lc]\tListar contas
    [nu]\tNovo usuário
    [q]\tSair
    => """
    return input(textwrap.dedent(menu))


def depositar(saldo, valor, extrato, /):
   if valor <= 0:
       print("valor invalido")
       return saldo, extrato
   else:
        saldo += valor 
        extrato += f"Deposito: R$ {valor:.2f}\n"

        return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    
    if valor <= 0:
        print("valor invalido")
        return saldo, extrato
    elif valor > limite:
        print("valor acima do limite")
        return saldo, extrato
    elif valor > saldo:
        print("Saldo insuficiente")
        return saldo, extrato
    elif numero_saques >= limite_saques:
        print("Limite de saque atingido")
        return saldo, extrato
    saldo = saldo - valor
    extrato += f"Saque: R$ {valor:.2f}\n"
    numero_saques += 1
    return saldo, extrato, numero_saques
    


def exibir_extrato(saldo, /, *, extrato):
    print("\n =======================EXTRATO BANCARIO====================")

    if not extrato:
       print("Nao foram realizadas movimentacoes.")
    else:
        print(extrato)
       
    print(f"Saldo: R$ {saldo:.2f}")
    print("==============================================================")


def criar_usuario(usuarios):

    cpf = input("CPF:")
    cpf = re.sub(r"\D", "", cpf)
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe usuário com esse CPF! @@@")
        return

    
    nome = input("Nome: ")
    data_nascimento = input("Digite sua data de nascimento (dd/mm/aaaa)")
    data_nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
    logradouro = input("Logradouro: ")
    cidade = input("Cidade: ")
    bairro = input("Bairro: ")
    numero = input("Numero: ")
    estado = input("Estado: ")

    endereco = {
        "logradouro": logradouro,
        "bairro": bairro,
        "numero": numero,
        "estado": estado,
        "cidade": cidade
    }
    
    usuario = {
        "nome": nome,
        "cpf": cpf,
        "data_nascimento" : data_nascimento,
        "endereco" : endereco
        
    }
    
    usuarios.append(usuario)

    print("\n-----------USUARIO CADASTADO COM SUCESSO-------------")
    print(usuario)

    return usuarios

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia, numero_conta, usuarios):
   
    cpf= input("Digite o cpf do usuarioo: ")
    cpf = re.sub(r"\D", "", cpf)
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:

        print("\n=== Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("\n@@@ Usuário não encontrado, fluxo de criação de conta encerrado! @@@")
    


def listar_contas(contas):
    for conta in contas:
        print(f"Nome: {conta['usuario']['nome']}")
        print(f"CPF: {conta['usuario']['cpf']}")
        print(f"Agencia: {conta['agencia']}")
        print(f"Numero da Conta: {conta['numero_conta']}")
        print("=" * 30)

def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))

            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))

            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "nu":
            criar_usuario(usuarios)

        elif opcao == "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)

        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


main()
