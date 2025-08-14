import pandas as pd
import random

# Tabuleiro 10x10
pontos_x = list("ABCDEFGHIJ")               # Define as colunas
pontos_y = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]   # Define as linhas

# Tabuleiro 6x6
#pontos_x = list("ABCDEF")               # Define as colunas
#pontos_y = [0, 1, 2, 3, 4, 5]   # Define as linhas

onda = '~'
colunas = [onda] * len(pontos_y) # Define as colunas

navio = 'N'
erro = 'X'
acerto = '#'

mensagens = {
    'Ganhou': "Parabéns! Você ganhou a partida. 🚀",
    'Perdeu': "❌ Você perdeu... 💥",
    'Empate': "Oh não, pelo jeito foi destruição mutua... 🤡",
    'Cancelada': "Você cancelou a partida."
}

class Jogo():
    def __init__(self, campo_jogador, campo_ataque, aliados, inimigos):
        self.jogador = campo_jogador    # Tabuleiro de navios do jogador
        self.ataque = campo_ataque      # Tabuleiro de ataques do jogador
        self.aliados = aliados          # Coordenadas dos navios do jogador
        self.tentativas_jogador = []    # Armazena onde o jogador atacou

        self.inimigos = inimigos        # Coordenadas dos navios do adversário
        self.tentativas_inimigo = []    # Armazena onde o computador atacou

        self.finalizado = False         # Determina se a partida acabou

    def definirPos(self, num_navios, jogador=True):

        while num_navios > 0:
            if (jogador):
                print("\nColoque os seus navios no campo de batalha...")
                print(f"Faltam {num_navios}\n")
                try:
                    posicionar = list(str(input("[S-Sair] Informe a coordenada para posicionar seus navios (ex. H2): ")).upper().strip())
                    coluna = posicionar[0]
                    
                    if coluna == 'S': # Cancelar partida
                        self.finalizado = True
                        break

                    linha = int(posicionar[1])

                    if (0 <= linha <= 9) and coluna in pontos_x:
                        if self.jogador.loc[linha, coluna] == onda:
                            self.jogador.loc[linha, coluna] = navio
                            self.aliados.append(coluna + str(linha))
                            print('\n\n')
                            print(self.jogador)
                            num_navios -= 1
                        else:
                            print(f"As coordenadas {posicionar} já está ocupada.")
                    else:
                        print(f"{pos_coluna}{pos_linha} não existe no tabuleiro. Valores min e max são, respectivamente, A0 e J9.")
                except Exception as error:
                    print(f"Adicione corretamente uma coordenada, por exemplo, A4, I9, J3 e D2. Por favor, tente novamente.")
            else: # Definir os navios do computador
                coluna = random.choice(pontos_x)
                linha = random.choice(pontos_y)
                posicionar = f'{coluna}{linha}'

                #print(f"{num_navios} - Tentando posicionar em: ", posicionar)

                if posicionar not in self.inimigos:
                    self.inimigos.append(f'{coluna}{linha}')
                    num_navios -= 1

    def ataqueJogador(self):
        coord_ataque = str(input("\nInforme a coordenada de ataque (ex. A5): ")).upper().strip()
        coluna = list(coord_ataque)[0]

        if coluna == 'S': # Cancelar partida
            self.finalizado = True
            return

        linha = int(list(coord_ataque)[1])

        if coord_ataque in self.tentativas_jogador:
            print(f"\n🚫 Você já atacou essa coordenada.")
        else:
            self.tentativas_jogador.append(coord_ataque)
            print(f"\nJogador já atacou: {self.tentativas_jogador}")

            if coord_ataque in self.inimigos:
                print("\n💥 Navio inimigo atingido...")

                self.ataque.loc[linha, coluna] = acerto

                self.inimigos.remove(coord_ataque)
            else:
                self.ataque.loc[linha, coluna] = erro
                print("\n❌ Você errou o missel...")

    def ataqueAdversario(self):
        while True:
            coluna = random.choice(pontos_x)
            linha = random.choice(pontos_y)
            coord_ataque = coluna + str(linha)

            if coord_ataque in self.tentativas_inimigo:
                pass
            else:
                print(f"\nInimigo atacou {coord_ataque}")
                if coord_ataque in self.aliados:
                    print("\n💥 Seu navio foi atingido...")

                    self.jogador.loc[linha, coluna] = acerto
                    self.tentativas_inimigo.append(coord_ataque)
                    self.aliados.remove(coord_ataque)
                    #print("Inimigou tentou atingir: ", self.tentativas_inimigo)
                    break
                else:
                    print("❌ Inimigo errou o missel...")
                    self.jogador.loc[linha, coluna] = erro
                    self.tentativas_inimigo.append(coord_ataque)
                    #print("Inimigou tentou atingir: ", self.tentativas_inimigo)
                    break

    def fimPartida(self, resultado):
        print('\n\n')
        print(mensagens.get(resultado, "Resultado desconhecido"))
        self.finalizado = True


def criarTabuleiro():
    return pd.DataFrame(onda, index=pontos_y, columns=pontos_x)


def iniciar():

    # Preenche as linhas e colunas com as ondas '~'
    tabuleiro = criarTabuleiro()  # Armazena informações para UI do jogo
    
    print("\nTabuleiro (Batalha Naval):")
    print(tabuleiro)
     
    jogador_navios = []         # Armazena as posições dos navios do jogador
    adversario_navios = []      # Armazena as posições dos navios do adversário

    tabuleiro_ataque = criarTabuleiro()
    #print(tabuleiro_ataque)

    num_navios = int(input("\nInforme a quantidade de navios no jogo (ex. 10): "))

    partida = Jogo(tabuleiro, tabuleiro_ataque, jogador_navios, adversario_navios)
    partida.definirPos(num_navios)                # Posiciona os navios do jogador

    partida.definirPos(num_navios, jogador=False)   # Posiciona os navios do adversário

    #print("\nNavio adversario: ", adversario_navios)
    #print("Navio jogador: ", jogador_navios)

    print("\nSeu tabuleiro está da seguinte forma:")
    print(tabuleiro)

    while True:
        if (partida.finalizado == False):
            # Turno do jogador
            partida.ataqueJogador()

            # Turno do computador
            partida.ataqueAdversario()

            print("\nSeu tabuleiro está da seguinte forma:")
            print(tabuleiro)

            print("\nO tabuleiro inimigo está da seguinte maneira:")
            print(tabuleiro_ataque)

        # Resultados possíveis
        if len(adversario_navios) == 0 and len(jogador_navios) == 0:
            partida.fimPartida('Empate')
        elif len(adversario_navios) == 0:
            partida.fimPartida('Ganhou')
        elif len(jogador_navios) == 0:
            partida.fimPartida('Perdeu')

        #print("\nNavio adversario: ", adversario_navios)
        #print("Navio jogador: ", jogador_navios)

        if (partida.finalizado):
            break

if __name__ == '__main__':
    iniciar()
