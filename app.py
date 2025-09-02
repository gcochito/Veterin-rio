import os

from funcoes import *

pets = {}

while True:
    os.system("cls")
    print("BEM VINDO AO SISTEMA DE CADASTRO")
    print("SELECIONE A OPÇÃO QUE DESEJA")
    print("1 - CADASTRO")
    print("2 - LISTAR")
    print("3 - ATUALIZAR CADASTRO")
    print("0 - SAIR")
    escolha = int(input("--> "))

    if escolha == 1:
        cadastro(pets=pets)
    elif escolha == 2:
        listar(pets=pets)
    elif escolha == 3:
        atualizar(pets=pets)
    elif escolha == 0:
        print("SAINDO...")
        os.system("pause")
        break
    else:
        print("ESCOLHA INVALIDA")
        os.system("pause")