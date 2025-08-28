import subprocess
import platform
import time
from colorama import Fore, Back
from datetime import datetime

def exibir_saldo():
    global saldo
    if saldo <= 0:
        print( f"\nSeu saldo atual é de {Fore.RED}R$ {saldo:.2f}{Fore.RESET}")
    else:
        print(f"\nSeu saldo atual é de {Fore.LIGHTBLUE_EX}R$ {saldo:.2f}{Fore.RESET}")

def valida_valor(valor):
    if not valor.isdigit():
        print(Fore.RED + "Operação falhou! O valor informado é inválido." + Fore.RESET)
    elif float(valor) <= 0:
        print(Fore.RED + "Operação falhou! O valor deve ser maior que zero." + Fore.RESET)
    else:
        return True
    return False
def data_atual():
    now = datetime.now()
    data = now.strftime("%d/%m/%Y")
    hora = now.strftime("%H:%M:%S")
    return data, hora

def depositar():
    global saldo
    global extrato
    valor = input("Informe o valor do depósito: ")
    if not valida_valor(valor):
        return
    valor = float(valor)
    saldo += valor
    data, hora = data_atual()
    print(Fore.LIGHTGREEN_EX + f"Depósito de R$ {valor:.2f} realizado com sucesso" + Fore.RESET)
    print(Fore.LIGHTBLUE_EX + f"Data: {data} - Hora: {hora}" + Fore.RESET)
    extrato.append(("Depósito", valor, data, hora, Fore.LIGHTGREEN_EX))

def sacar():
    global saldo
    global extrato
    global saques_realizados_dia
    global MAX_SAQUES

    data, hora = data_atual()
    saques_realizados_dia = len([saque for saque in extrato if saque[2] == data and saque[0] == "Saque"])

    print(f"saque realizado antes de somar o saque atual: {saques_realizados_dia}")
    valor = input("Informe o valor do saque: ")
    if not valida_valor(valor):
        return
    valor = float(valor)
    if saldo < valor:
        print(Fore.RED+ "Saldo insuficiente" + Fore.RESET)
    else:
        if saques_realizados_dia >= MAX_SAQUES:
            print(Fore.RED + f"Operação falhou! O número máximo de saques diários é {MAX_SAQUES}." + Fore.RESET)
            return
        if valor > VALOR_SAQUE:
            print(Fore.RED + f"Operação falhou! O valor máximo para saque é de R$ {VALOR_SAQUE:.2f}." + Fore.RESET)
            return
        saldo -= valor
        saques_realizados_dia += 1
        print(Fore.LIGHTGREEN_EX + f"Saque de R$ {valor:.2f} realizado com sucesso" + Fore.RESET)
        print(Fore.LIGHTBLUE_EX + f"Data: {data} - Hora: {hora}" + Fore.RESET)
        print(Fore.LIGHTBLUE_EX + f"Você pode realizar mais {MAX_SAQUES - saques_realizados_dia} saques hoje." + Fore.RESET)
        extrato.append(("Saque", valor, data, hora, Fore.LIGHTRED_EX))

def exibir_extrato():
    global saldo
    global extrato
    global saques_realizados_dia
    global MAX_SAQUES

    print(" Extrato ".center(70, "="))
    if not extrato:
        print(Fore.RED + "Não foram realizadas movimentações." + Fore.RESET)
    else:
        print(f"{Fore.LIGHTYELLOW_EX}{Back.BLUE}{'Operação'.ljust(20)}{'(R$) Valor'.rjust(20)}{'Data às Hora'.rjust(30)}{Fore.RESET}{Back.RESET}")

        for e in sorted(extrato, key=lambda x: (x[2], x[3])):
            tipo, valor, data, hora, cor = e
            print(f"{cor}{tipo.ljust(20)}{str(f'R$ {valor:.2f}').rjust(20)}{str(f'em {data} às {hora}').rjust(30)}{Fore.RESET}")

        print("".center(70, "="))

    
def limpar_tela(titulo = 1):
    comando = "cls" if platform.system() == "Windows" else "clear"
    subprocess.call(comando, shell=True)
    if titulo == 1:
        titulo_banco = Fore.CYAN + f"""
        {''.center(30, "#")}
        {'   VMartins Bank   '.center(30, "#")}
        {''.center(30, "#")}
        """ + Fore.RESET
        print(titulo_banco)

MAX_SAQUES = 3
VALOR_SAQUE = 500.0

saques_realizados_dia = 0
saldo = 0.0
#depositos = []
#saques = []
extrato = []

caracter_separador = "="
titulo_menu = " Menu ".title().center(30, caracter_separador)
separador = "".center(30, caracter_separador)

menu = Fore.WHITE + f"""
{titulo_menu}
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
{separador}
Escolha uma opção: """


limpar_tela()
while True:
    opcao = input(menu)
    limpar_tela()
    if opcao == "d":
        depositar()
        exibir_saldo()
    elif opcao == "s":
        sacar()
        exibir_saldo()
    elif opcao == "e":
        exibir_extrato()
        exibir_saldo()
    elif opcao == "q":
        print("Saindo...")
        time.sleep(2)
        print("Obrigado por usar nosso sistema bancário!")
        time.sleep(5)
        limpar_tela(0)
        break
    else:
        print(Fore.RED + "\n\rOpção inválida. Tente novamente." + Fore.RESET)

    input(Fore.YELLOW + "\nPressione Enter para continuar..." + Fore.RESET)
    limpar_tela()