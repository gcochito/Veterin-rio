import os
from classes import *


def cadastro(pets):
    while True:
        os.system("cls")
        print("--TELA DE CADASTRO---")
        print("")
        especie = int(input("Informe a especie do seu pet\n1 - Cachorro\n2 - Gato\n3 - Coelho\n0 - SAIR\n--> "))
        if especie > 0 and especie < 4:
            nome = input("Informe o nome do pet: ")
            raca = input("Informe a raça do pet: ")
            cor = input("Informe a cor do pet: ")
            peso = float(input("Informe o peso do pet: "))
            
            if especie == 1:
                pets[len(pets) + 1] = Cachorro(nome=nome, raca=raca, cor=cor, peso=peso)
                print("\nCachorro adicionado com sucesso")
                while True:
                    opcao = int(input("1 - Adicionar outro pet\n0 - Sair\n--> "))
                    if opcao == 1 or opcao == 0:
                        break
                if opcao == 0:
                    break

            elif especie == 2:
                pets[len(pets) + 1] = Gato(nome=nome, raca=raca, cor=cor, peso=peso)
                print("\nGato adicionado com sucesso")
                while True:
                    opcao = int(input("1 - Adicionar outro pet\n0 - Sair\n--> "))
                    if opcao == 1 or opcao == 0:
                        break
                if opcao == 0:
                    break

            elif especie == 3:
                pets[len(pets) + 1] = Coelho(nome=nome, raca=raca, cor=cor, peso=peso)
                print("\nCoelho adicionado com sucesso")
                while True:
                    opcao = int(input("1 - Adicionar outro pet\n0 - Sair\n--> "))
                    if opcao == 1 or opcao == 0:
                        break
                if opcao == 0:
                    break

        elif especie == 0:
            print("SAINDO... ")
            os.system("pause")
            break
        else:
            print("Especie Invalida")
            while True:
                tentativa = int(input("1 - Tentar novamente\n0 - SAIR\n--> "))
                if tentativa == 0 or tentativa == 1:                    
                    break
            if tentativa == 0:
                break
                
def listar(pets):
    os.system("cls")
    print("--LISTAR TODOS OS PETS---")
    print("")
    
    for chave, valor in pets.items():
        print(f"{chave}° - \t{valor.getNome()}\n\t{valor.getRaca()}\n\t{valor.getCor()}\n\t{valor.getPeso()}")
    
    os.system("pause")

def atualizar(pets):
    listar(pets=pets)

    alterar = int(input("Informe o pet que deseja alterar\n-->"))
    caracteristica = int(input("Qual caracteristica quer alterar\n1 - Nome\n2 - Raca\n3 - Cor\n4 - Peso\n-->"))

    if caracteristica == 1:
        nome = input("Informe o nome do PET\n-->")
        pets[alterar].setNome(nome)
    elif caracteristica == 2:
        raca = input("Informe o raça do PET\n-->")
        pets[alterar].setRaca(raca)
    elif caracteristica == 3:
        cor = input("Informe o cor do PET\n-->")
        pets[alterar].setCor(cor)
    elif caracteristica == 4:
        peso = input("Informe o peso do PET\n-->")
        pets[alterar].setPeso(peso)

    listar(pets=pets)