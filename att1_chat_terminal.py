"""
Lista de exercícios com classes em Python.
Arquivo reorganizado, com correções e uma área de testes no terminal.
"""

from random import randint


# ============================================================
# 1) CLASSE BOLA
# ============================================================
class Bola:
    def __init__(self, cor, circunferencia, material):
        self.cor = cor
        self.circunferencia = circunferencia
        self.material = material

    def trocaCor(self, nova_cor):
        self.cor = nova_cor

    def mostraCor(self):
        return self.cor


# ============================================================
# 2) CLASSE QUADRADO
# ============================================================
class Quadrado:
    def __init__(self, lado):
        self.lado = lado

    def mudarValorLado(self, novo_lado):
        self.lado = novo_lado

    def retornarValorLado(self):
        return self.lado

    def calcularArea(self):
        return self.lado ** 2


# ============================================================
# 3) CLASSE RETANGULO (PISOS E RODAPÉS)
# ============================================================
class RetanguloLocal:
    def __init__(self, ladoA, ladoB):
        self.ladoA = ladoA
        self.ladoB = ladoB

    def mudarValorLados(self, novo_ladoA, novo_ladoB):
        self.ladoA = novo_ladoA
        self.ladoB = novo_ladoB

    def retornarValorLados(self):
        return self.ladoA, self.ladoB

    def calcularArea(self):
        return self.ladoA * self.ladoB

    def calcularPerimetro(self):
        return 2 * (self.ladoA + self.ladoB)


# ============================================================
# 4) CLASSE PESSOA
# ============================================================
class Pessoa:
    def __init__(self, nome, idade, peso, altura):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura

    def envelhecer(self):
        self.idade += 1
        if self.idade < 21:
            self.crescer(0.5)

    def engordar(self, peso_ganho):
        self.peso += peso_ganho

    def emagrecer(self, peso_perdido):
        self.peso -= peso_perdido

    def crescer(self, altura_crescida):
        self.altura += altura_crescida


# ============================================================
# 5) CLASSE CONTA CORRENTE
# ============================================================
class ContaCorrente:
    def __init__(self, numero_conta, nome_correntista, saldo=0):
        self.numero_conta = numero_conta
        self.nome_correntista = nome_correntista
        self.saldo = saldo

    def alterarNome(self, novo_nome):
        self.nome_correntista = novo_nome

    def deposito(self, valor):
        if valor > 0:
            self.saldo += valor
        else:
            print("Valor de depósito inválido.")

    def saque(self, valor):
        if valor <= 0:
            print("Valor de saque inválido.")
        elif valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente para saque.")


# ============================================================
# 6) CLASSE TV
# ============================================================
class TV:
    def __init__(self, canal=1, volume=10):
        self.canal = canal
        self.volume = volume

    def mudarCanal(self, novo_canal):
        if 1 <= novo_canal <= 100:
            self.canal = novo_canal
        else:
            print("Número do canal inválido. Deve ser entre 1 e 100.")

    def aumentarVolume(self):
        if self.volume < 100:
            self.volume += 1
        else:
            print("Volume já está no máximo.")

    def diminuirVolume(self):
        if self.volume > 0:
            self.volume -= 1
        else:
            print("Volume já está no mínimo.")


# ============================================================
# 7) CLASSE TAMAGUSHI
# ============================================================
class Tamagushi:
    def __init__(self, nome, fome, saude, idade):
        self.nome = nome
        self.fome = fome
        self.saude = saude
        self.idade = idade

    def alterarNome(self, novo_nome):
        self.nome = novo_nome

    def alterarFome(self, nova_fome):
        self.fome = nova_fome

    def alterarSaude(self, nova_saude):
        self.saude = nova_saude

    def alterarIdade(self, nova_idade):
        self.idade = nova_idade

    def retornarNome(self):
        return self.nome

    def retornarFome(self):
        return self.fome

    def retornarSaude(self):
        return self.saude

    def retornarIdade(self):
        return self.idade

    def calcularHumor(self):
        if self.fome < 5 and self.saude > 5:
            return "Feliz"
        if self.fome >= 5 and self.saude > 5:
            return "Com fome"
        if self.fome < 5 and self.saude <= 5:
            return "Doente"
        return "Triste"


# ============================================================
# 8) CLASSE MACACO
# ============================================================
class Macaco:
    def __init__(self, nome):
        self.nome = nome
        self.bucho = []

    def comer(self, alimento):
        if isinstance(alimento, Macaco):
            self.bucho.append(f"Macaco: {alimento.nome}")
        else:
            self.bucho.append(alimento)

    def verBucho(self):
        return self.bucho

    def digerir(self):
        if self.bucho:
            return self.bucho.pop(0)
        return None


# ============================================================
# 9) CLASSES PONTO E RETANGULO
# ============================================================
class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class RetanguloPonto:
    def __init__(self, largura, altura, vertice_inferior_esquerdo):
        self.largura = largura
        self.altura = altura
        self.vertice_inferior_esquerdo = vertice_inferior_esquerdo

    def encontrarCentro(self):
        centro_x = self.vertice_inferior_esquerdo.x + self.largura / 2
        centro_y = self.vertice_inferior_esquerdo.y + self.altura / 2
        return Ponto(centro_x, centro_y)

    def alterarValores(self, largura, altura, x, y):
        self.largura = largura
        self.altura = altura
        self.vertice_inferior_esquerdo = Ponto(x, y)


def imprimirPonto(ponto):
    print(f"Ponto: ({ponto.x}, {ponto.y})")


# ============================================================
# 10) CLASSE BOMBA DE COMBUSTÍVEL
# ============================================================
class BombaCombustivel:
    def __init__(self, tipoCombustivel, valorLitro, quantidadeCombustivel):
        self.tipoCombustivel = tipoCombustivel
        self.valorLitro = valorLitro
        self.quantidadeCombustivel = quantidadeCombustivel

    def abastecerPorValor(self, valor):
        litros_abastecidos = valor / self.valorLitro
        if litros_abastecidos <= self.quantidadeCombustivel:
            self.quantidadeCombustivel -= litros_abastecidos
            print(f"Abastecido {litros_abastecidos:.2f} litros.")
        else:
            print("Quantidade de combustível insuficiente na bomba.")

    def abastecerPorLitro(self, litros):
        valor_a_pagar = litros * self.valorLitro
        if litros <= self.quantidadeCombustivel:
            self.quantidadeCombustivel -= litros
            print(f"Valor a pagar: R${valor_a_pagar:.2f}")
        else:
            print("Quantidade de combustível insuficiente na bomba.")

    def alterarValor(self, novo_valor):
        self.valorLitro = novo_valor

    def alterarCombustivel(self, novo_tipo):
        self.tipoCombustivel = novo_tipo

    def alterarQuantidadeCombustivel(self, nova_quantidade):
        self.quantidadeCombustivel = nova_quantidade


# ============================================================
# 11) CLASSE CARRO
# ============================================================
class Carro:
    def __init__(self, consumo):
        self.consumo = consumo
        self.nivel_combustivel = 0

    def andar(self, distancia):
        combustivel_necessario = distancia / self.consumo
        if combustivel_necessario <= self.nivel_combustivel:
            self.nivel_combustivel -= combustivel_necessario
            print(f"Andou {distancia} km.")
        else:
            print("Combustível insuficiente para andar essa distância.")

    def obterGasolina(self):
        return self.nivel_combustivel

    def adicionarGasolina(self, litros):
        self.nivel_combustivel += litros


# ============================================================
# 12) CLASSE CONTA DE INVESTIMENTO
# ============================================================
class ContaInvestimento:
    def __init__(self, saldo_inicial, taxa_juros):
        self.saldo = saldo_inicial
        self.taxa_juros = taxa_juros

    def adicioneJuros(self):
        juros = self.saldo * (self.taxa_juros / 100)
        self.saldo += juros


# ============================================================
# 13) CLASSE FUNCIONARIO
# ============================================================
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def devolverNome(self):
        return self.nome

    def devolverSalario(self):
        return self.salario

    def aumentarSalario(self, porcentualDeAumento):
        aumento = self.salario * (porcentualDeAumento / 100)
        self.salario += aumento


# ============================================================
# 14) CLASSE BICHINHO VIRTUAL++
# ============================================================
class BichinhoVirtual:
    def __init__(self, nome, fome=randint(0, 10), tedio=randint(0, 10)):
        self.nome = nome
        self.fome = fome
        self.tedio = tedio

    def alimentar(self, quantidade_comida):
        self.fome -= quantidade_comida
        if self.fome < 0:
            self.fome = 0

    def brincar(self, tempo_brincadeira):
        self.tedio -= tempo_brincadeira
        if self.tedio < 0:
            self.tedio = 0

    def ouvir(self):
        return f"{self.nome} -> Fome: {self.fome} | Tédio: {self.tedio}"

    def __str__(self):
        return f"Bichinho: {self.nome}, Fome: {self.fome}, Tédio: {self.tedio}"


# ============================================================
# ÁREA DE TESTES NO TERMINAL
# ============================================================
def separador(titulo):
    print("\n" + "=" * 60)
    print(titulo)
    print("=" * 60)


# 1

def testar_bola():
    separador("TESTE 1 - CLASSE BOLA")
    bola = Bola("Azul", 30, "Couro")
    print("Cor atual:", bola.mostraCor())
    bola.trocaCor("Vermelha")
    print("Nova cor:", bola.mostraCor())


# 2

def testar_quadrado():
    separador("TESTE 2 - CLASSE QUADRADO")
    quadrado = Quadrado(4)
    print("Lado:", quadrado.retornarValorLado())
    print("Área:", quadrado.calcularArea())
    quadrado.mudarValorLado(6)
    print("Novo lado:", quadrado.retornarValorLado())
    print("Nova área:", quadrado.calcularArea())


# 3

def testar_retangulo_local():
    separador("TESTE 3 - RETÂNGULO (PISOS E RODAPÉS)")
    ladoA = float(input("Digite a largura do local: "))
    ladoB = float(input("Digite o comprimento do local: "))
    local = RetanguloLocal(ladoA, ladoB)
    print(f"Área do local: {local.calcularArea():.2f} m²")
    print(f"Quantidade de rodapés: {local.calcularPerimetro():.2f} metros")


# 4

def testar_pessoa():
    separador("TESTE 4 - CLASSE PESSOA")
    pessoa = Pessoa("Leandro", 20, 70, 175)
    print(f"Antes: idade={pessoa.idade}, altura={pessoa.altura} cm, peso={pessoa.peso} kg")
    pessoa.envelhecer()
    pessoa.engordar(2)
    pessoa.emagrecer(1)
    print(f"Depois: idade={pessoa.idade}, altura={pessoa.altura} cm, peso={pessoa.peso} kg")


# 5

def testar_conta_corrente():
    separador("TESTE 5 - CLASSE CONTA CORRENTE")
    conta = ContaCorrente("12345-6", "Leandro", 100)
    print("Saldo inicial:", conta.saldo)
    conta.deposito(50)
    conta.saque(30)
    print("Saldo final:", conta.saldo)


# 6

def testar_tv():
    separador("TESTE 6 - CLASSE TV")
    tv = TV()
    print(f"Canal inicial: {tv.canal} | Volume inicial: {tv.volume}")
    tv.mudarCanal(12)
    tv.aumentarVolume()
    tv.aumentarVolume()
    tv.diminuirVolume()
    print(f"Canal atual: {tv.canal} | Volume atual: {tv.volume}")


# 7

def testar_tamagushi():
    separador("TESTE 7 - CLASSE TAMAGUSHI")
    pet = Tamagushi("Tama", 3, 8, 2)
    print("Nome:", pet.retornarNome())
    print("Fome:", pet.retornarFome())
    print("Saúde:", pet.retornarSaude())
    print("Idade:", pet.retornarIdade())
    print("Humor:", pet.calcularHumor())


# 8

def testar_macaco():
    separador("TESTE 8 - CLASSE MACACO")
    macaco1 = Macaco("Kiko")
    macaco2 = Macaco("Chico")

    macaco1.comer("Banana")
    macaco1.comer("Maçã")
    macaco1.comer("Melancia")
    print(f"Bucho do {macaco1.nome}:", macaco1.verBucho())

    macaco2.comer("Uva")
    macaco2.comer(macaco1)
    print(f"Bucho do {macaco2.nome}:", macaco2.verBucho())

    digerido = macaco2.digerir()
    print(f"{macaco2.nome} digeriu:", digerido)
    print(f"Bucho do {macaco2.nome} agora:", macaco2.verBucho())


# 9

def testar_ponto_retangulo():
    separador("TESTE 9 - CLASSES PONTO E RETÂNGULO")
    ponto_inicial = Ponto(0, 0)
    retangulo = RetanguloPonto(10, 6, ponto_inicial)
    centro = retangulo.encontrarCentro()
    print("Centro inicial do retângulo:")
    imprimirPonto(centro)

    alterar = input("Deseja alterar os valores do retângulo? (s/n): ").strip().lower()
    if alterar == "s":
        largura = float(input("Nova largura: "))
        altura = float(input("Nova altura: "))
        x = float(input("Novo x do vértice inferior esquerdo: "))
        y = float(input("Novo y do vértice inferior esquerdo: "))
        retangulo.alterarValores(largura, altura, x, y)
        novo_centro = retangulo.encontrarCentro()
        print("Novo centro do retângulo:")
        imprimirPonto(novo_centro)


# 10

def testar_bomba_combustivel():
    separador("TESTE 10 - CLASSE BOMBA DE COMBUSTÍVEL")
    bomba = BombaCombustivel("Gasolina", 5.99, 100)
    bomba.abastecerPorValor(50)
    bomba.abastecerPorLitro(10)
    print(f"Combustível restante na bomba: {bomba.quantidadeCombustivel:.2f} litros")


# 11

def testar_carro():
    separador("TESTE 11 - CLASSE CARRO")
    meu_fusca = Carro(15)
    meu_fusca.adicionarGasolina(20)
    print(f"Combustível inicial: {meu_fusca.obterGasolina():.2f} litros")
    meu_fusca.andar(100)
    print(f"Combustível restante: {meu_fusca.obterGasolina():.2f} litros")


# 12

def testar_conta_investimento():
    separador("TESTE 12 - CLASSE CONTA DE INVESTIMENTO")
    conta = ContaInvestimento(1000, 10)
    for i in range(5):
        conta.adicioneJuros()
        print(f"Após aplicação {i + 1}: R${conta.saldo:.2f}")


# 13

def testar_funcionario():
    separador("TESTE 13 - CLASSE FUNCIONÁRIO")
    funcionario = Funcionario("Harry", 25000)
    print(f"Funcionário: {funcionario.devolverNome()} | Salário: R${funcionario.devolverSalario():.2f}")
    funcionario.aumentarSalario(10)
    print(f"Novo salário: R${funcionario.devolverSalario():.2f}")


# 14

def testar_bichinho_virtual():
    separador("TESTE 14 - CLASSE BICHINHO VIRTUAL++")
    fazenda = [
        BichinhoVirtual("Bichinho 1"),
        BichinhoVirtual("Bichinho 2"),
        BichinhoVirtual("Bichinho 3"),
    ]

    while True:
        print("\n1 - Ouvir todos os bichinhos")
        print("2 - Alimentar todos")
        print("3 - Brincar com todos")
        print("4 - Sair")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            for bichinho in fazenda:
                print(bichinho.ouvir())
        elif escolha == "2":
            comida = int(input("Quantidade de comida para cada bichinho: "))
            for bichinho in fazenda:
                bichinho.alimentar(comida)
            print("Todos os bichinhos foram alimentados.")
        elif escolha == "3":
            tempo = int(input("Tempo de brincadeira para cada bichinho: "))
            for bichinho in fazenda:
                bichinho.brincar(tempo)
            print("Você brincou com todos os bichinhos.")
        elif escolha == "42":
            for bichinho in fazenda:
                print(bichinho)
        elif escolha == "4":
            break
        else:
            print("Opção inválida.")


# ============================================================
# MENU PRINCIPAL
# ============================================================
def exibir_menu():
    print("\n" + "#" * 70)
    print("MENU DE TESTES - ESCOLHA QUAL PROGRAMA EXECUTAR NO TERMINAL")
    print("#" * 70)
    print("1  - Classe Bola")
    print("2  - Classe Quadrado")
    print("3  - Classe Retângulo (pisos e rodapés)")
    print("4  - Classe Pessoa")
    print("5  - Classe Conta Corrente")
    print("6  - Classe TV")
    print("7  - Classe Tamagushi")
    print("8  - Classe Macaco")
    print("9  - Classes Ponto e Retângulo")
    print("10 - Classe Bomba de Combustível")
    print("11 - Classe Carro")
    print("12 - Classe Conta de Investimento")
    print("13 - Classe Funcionário")
    print("14 - Classe Bichinho Virtual++")
    print("0  - Sair")


def main():
    opcoes = {
        "1": testar_bola,
        "2": testar_quadrado,
        "3": testar_retangulo_local,
        "4": testar_pessoa,
        "5": testar_conta_corrente,
        "6": testar_tv,
        "7": testar_tamagushi,
        "8": testar_macaco,
        "9": testar_ponto_retangulo,
        "10": testar_bomba_combustivel,
        "11": testar_carro,
        "12": testar_conta_investimento,
        "13": testar_funcionario,
        "14": testar_bichinho_virtual,
    }

    while True:
        exibir_menu()
        escolha = input("Digite a opção desejada: ").strip()

        if escolha == "0":
            print("Encerrando o programa.")
            break

        funcao = opcoes.get(escolha)
        if funcao:
            funcao()
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
