# • Classe Bola: Crie uma classe que modele uma bola:
# a. Atributos: Cor, circunferência, material
# b. Métodos: trocaCor e mostraCor

class Bola:
    def __init__(self, cor, circunferencia, material):
        self.cor = cor
        self.circunferencia = circunferencia
        self.material = material

    def trocaCor(self, nova_cor):
        self.cor = nova_cor

    def mostraCor(self):
        return self.cor
    
# • Classe Quadrado: Crie uma classe que modele um quadrado:
# a. Atributos: Tamanho do lado
# b. Métodos: Mudar valor do Lado, Retornar valor do Lado e calcular Área;

class Quadrado:
    def __init__(self, lado):
        self.lado = lado

    def mudarValorLado(self, novo_lado):
        self.lado = novo_lado

    def retornarValorLado(self):
        return self.lado

    def calcularArea(self):
        return self.lado ** 2
    
# • Classe Retangulo: Crie uma classe que modele um retangulo:
# a. Atributos: LadoA, LadoB (ou Comprimento e Largura, ou Base e Altura, a escolher)
# b. Métodos: Mudar valor dos lados, Retornar valor dos lados, calcular Área e calcular Perímetro;
# c. Crie um programa que utilize esta classe. Ele deve pedir ao usuário que informe as medidades de um local. Depois, deve criar um objeto com as medidas e calcular a quantidade de pisos e de rodapés necessárias para o local.

class Retangulo:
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
    
# • Classe Pessoa: Crie uma classe que modele uma pessoa:
# a. Atributos: nome, idade, peso e altura
# b. Métodos: envelhecer, engordar, emagrecer, crescer.
# Obs: Por padrão, a cada ano que nossa pessoa envelhece, sendo a idade dela menor que 21 anos,
# ela deve crescer 0,5 cm.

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

# • Classe Conta Corrente: Crie uma classe para implementar uma conta corrente. A classe deve
# possuir os seguintes atributos: número da conta, nome do correntista e saldo. Os métodos são os
# seguintes: alterarNome, depósito e saque. No construtor, saldo é opcional, com valor default zero e os
# demais atributos são obrigatórios.

class ContaCorrente:
    def __init__(self, numero_conta, nome_correntista, saldo=0):
        self.numero_conta = numero_conta
        self.nome_correntista = nome_correntista
        self.saldo = saldo

    def alterarNome(self, novo_nome):
        self.nome_correntista = novo_nome

    def deposito(self, valor):
        self.saldo += valor

    def saque(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente para saque.")

# • Classe TV: Faça um programa que simule um televisor criando-o como um objeto. O usuário deve
# ser capaz de informar o número do canal e aumentar ou diminuir o volume. Certifique-se de que o
# número do canal e o nível do volume permanecem dentro de faixas válidas.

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

# • Classe Bichinho Virtual: Crie uma classe que modele um Tamagushi (Bichinho Eletrônico):
# a. Atributos: Nome, Fome, Saúde e Idade
# b. Métodos: Alterar Nome, Fome, Saúde e Idade; Retornar Nome, Fome, Saúde e Idade
# Obs: Existe mais uma informação que devemos levar em consideração, o Humor do nosso tamagushi,
# este humor é uma combinação entre os atributos Fome e Saúde, ou seja, um campo calculado, então
# não devemos criar um atributo para armazenar esta informação por que ela pode ser calculada a
# qualquer momento.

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
        elif self.fome >= 5 and self.saude > 5:
            return "Com fome"
        elif self.fome < 5 and self.saude <= 5:
            return "Doente"
        else:
            return "Triste"
        
# • Classe Macaco: Desenvolva uma classe Macaco, que possua os atributos nome e bucho (estomago)
# e pelo menos os métodos comer(), verBucho() e digerir(). Faça um programa ou teste interativamente,
# criando pelo menos dois macacos, alimentando-os com pelo menos 3 alimentos diferentes e verificando o conteúdo do estomago a cada refeição. Experimente fazer com que um macaco coma o outro. É possível criar um macaco canibal?

class Macaco:
    def __init__(self, nome):
        self.nome = nome
        self.bucho = []

    def comer(self, alimento):
        self.bucho.append(alimento)

    def verBucho(self):
        return self.bucho

    def digerir(self):
        if self.bucho:
            self.bucho.pop(0)

# • Classe Ponto e Retangulo: Faça um programa completo utilizando funções e classes que:
# a. Possua uma classe chamada Ponto, com os atributos x e y.
# b. Possua uma classe chamada Retangulo, com os atributos largura e altura.
# c. Possua uma função para imprimir os valores da classe Ponto
# d. Possua uma função para encontrar o centro de um Retângulo.
# e. Você deve criar alguns objetos da classe Retangulo.
# f. Cada objeto deve ter um vértice de partida, por exemplo, o vértice inferior esquerdo do retângulo, que deve ser um objeto da classe Ponto.
# g. A função para encontrar o centro do retângulo deve retornar o valor para um objeto do tipo ponto que indique os valores de x e y para o centro do objeto.
# h. O valor do centro do objeto deve ser mostrado na tela
# i. Crie um menu para alterar os valores do retângulo e imprimir o centro deste retângulo.

class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y
class Retangulo:
    def __init__(self, largura, altura, vertice_inferior_esquerdo):
        self.largura = largura
        self.altura = altura
        self.vertice_inferior_esquerdo = vertice_inferior_esquerdo

    def encontrarCentro(self):
        centro_x = self.vertice_inferior_esquerdo.x + self.largura / 2
        centro_y = self.vertice_inferior_esquerdo.y + self.altura / 2
        return Ponto(centro_x, centro_y)
    
def imprimirPonto(ponto):
    print(f"Ponto: ({ponto.x}, {ponto.y})")

# • Classe Bomba de Combustível: Faça um programa completo utilizando classes e métodos que:
# a. Possua uma classe chamada bombaCombustível, com no mínimo esses atributos:
# i. tipoCombustivel.
# ii. valorLitro
# iii. quantidadeCombustivel

# b. Possua no mínimo esses métodos:
# i. abastecerPorValor( ) – método onde é informado o valor a ser abastecido e mostra a quantidade de litros que foi colocada no veículo
# ii. abastecerPorLitro( ) – método onde é informado a quantidade em litros de combustível e mostra o valor a ser pago pelo cliente.
# iii. alterarValor( ) – altera o valor do litro do combustível.
# iv. alterarCombustivel( ) – altera o tipo do combustível.
# v. alterarQuantidadeCombustivel( ) – altera a quantidade de combustível restante na
# bomba.
# OBS: Sempre que acontecer um abastecimento é necessário atualizar a quantidade de
# combustível total na bomba.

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

# • Classe Carro: Implemente uma classe chamada Carro com as seguintes propriedades:
# a. Um veículo tem um certo consumo de combustível (medidos em km / litro) e uma certa quantidade de combustível no tanque.
# b. O consumo é especificado no construtor e o nível de combustível inicial é 0.
# c. Forneça um método andar( ) que simule o ato de dirigir o veículo por uma certa distância, reduzindo o nível de combustível no tanque de gasolina.
# d. Forneça um método obterGasolina( ), que retorna o nível atual de combustível.
# e. Forneça um método adicionarGasolina( ), para abastecer o tanque. Exemplo de uso:
# meuFusca = Carro(15)                # 15 quilômetros por litro de combustível.
# meuFusca.adicionarGasolina(20)      # abastece com 20 litros de combustível.
# meuFusca.andar(100)                 # anda 100 quilômetros.
# meuFusca.obterGasolina()            # Imprime o combustível que resta no tanque.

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

# • Classe Conta de Investimento: Faça uma classe chamada contaInvestimento que seja semelhante à
# classe contaBancaria, com a diferença de que se adicione um atributo taxaJuros. Forneça um
# construtor que configure tanto o saldo inicial como a taxa de juros. Forneça um método adicioneJuros
# (sem parâmetro explícito) que adicione juros à conta. Escreva um programa que construa uma
# poupança com um saldo inicial de R$1000,00 e uma taxa de juros de 10%. Depois aplique o método
# adicioneJuros() cinco vezes e imprime o saldo resultante.

class ContaInvestimento:
    def __init__(self, saldo_inicial, taxa_juros):
        self.saldo = saldo_inicial
        self.taxa_juros = taxa_juros

    def adicioneJuros(self):
        juros = self.saldo * (self.taxa_juros / 100)
        self.saldo += juros

# • Classe Funcionário: Implemente a classe Funcionário. Um empregado tem um nome (um string) e um salário(um double). Escreva um construtor com dois parâmetros (nome e salário) e métodos para devolver nome e salário. Escreva um pequeno programa que teste sua classe.
# • Aprimore a classe do exercício anterior para adicionar o método aumentarSalario (porcentualDeAumento) que aumente o salário do funcionário em uma certa porcentagem.
# • Exemplo de uso:
# harry = funcionário("Harry",25000)
# harry.aumentarSalario(10)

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

# • Classe Bichinho Virtual++: Melhore o programa do bichinho virtual, permitindo que o usuário
# especifique quanto de comida ele fornece ao bichinho e por quanto tempo ele brinca com o bichinho.
# Faça com que estes valores afetem quão rapidamente os níveis de fome e tédio caem.

# • Crie uma "porta escondida" no programa do bichinho virtual que mostre os valores exatos dos
# atributos do objeto. Consiga isto mostrando o objeto quando uma opção secreta, não listada no menu,
# for informada na escolha do usuário. Dica: acrescente um método especial str() à classe Bichinho.

# • Crie uma Fazenda de Bichinhos instanciando vários objetos bichinho e mantendo o controle deles
# através de uma lista. Imite o funcionamento do programa básico, mas ao invés de exigir que o usuário
# tome conta de um único bichinho, exija que ele tome conta da fazenda inteira. Cada opção do menu
# deveria permitir que o usuário executasse uma ação para todos os bichinhos (alimentar todos os
# bichinhos, brincar com todos os bichinhos, ou ouvir a todos os bichinhos). Para tornar o programa
# mais interessante, dê para cada bichinho um nível inicial aleatório de fome e tédio.

class BichinhoVirtual:
    def __init__(self, nome):
        self.nome = nome
        self.fome = 0
        self.tedio = 0

    def alimentar(self, quantidade_comida):
        self.fome -= quantidade_comida
        if self.fome < 0:
            self.fome = 0

    def brincar(self, tempo_brincadeira):
        self.tedio -= tempo_brincadeira
        if self.tedio < 0:
            self.tedio = 0

    def __str__(self):
        return f"Bichinho: {self.nome}, Fome: {self.fome}, Tédio: {self.tedio}"