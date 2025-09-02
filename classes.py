class Clinica:
    def __init__(self):
        self.__init__


class Animais(Clinica):
    def __init__(self, nome, peso, raca, cor):
        self.__nome = nome
        self.__peso = peso
        self.__raca = raca
        self.__cor = cor

    def getNome(self):
        return self.__nome
    
    def getCor(self):
        return self.__cor
    
    def getRaca(self):
        return self.__raca
    
    def getPeso(self):
        return self.__peso
    
    def setNome(self, nome):
        self.__nome = nome
        return self.__nome
    
    def setCor(self, cor):
        self.__cor = cor
        return self.__cor
    
    def setRaca(self, raca):
        self.__raca = raca
        return self.__raca

    def setPeso(self, peso):
        self.__peso = peso
        return self.__peso



class Cachorro (Animais):
    def latir(self):
        print("Au Au")


class Gato (Animais):
    def miar(self):
        print("Miau Miau")
    

class Coelho (Animais):
    def chiar(self):
        print("Chi Chi")
    