from random import randrange

def display_board(board):
    # A função aceita um parâmetro contendo o status atual da placa
    # e o imprime no console.
    for i in range(3):
        print("+-------+-------+-------+")
        print("|       |       |       |")
        for j in range(3):
            print(f"|   {board[i][j]}   ", end="")
        print("|")
        print("|       |       |       |")
    print("+-------+-------+-------+")

def enter_move(board):
    # A função aceita o status atual do tabuleiro, pergunta ao usuário sobre sua jogada, 
    # verifica a entrada e atualiza o quadro de acordo com a decisão do usuário.
    while True:
        try:
            move = int(input("Digite seu movimento: "))
            if move < 1 or move > 9:
                print("Movimento inválido! Escolha um número entre 1 e 9.")
                continue
            
            # Converter número para coordenadas do tabuleiro
            row = (move - 1) // 3
            col = (move - 1) % 3
            
            # Verificar se a posição está livre
            if board[row][col] in ['X', 'O']:
                print("Essa posição já está ocupada! Escolha outra.")
                continue
                
            # Atualizar o tabuleiro
            board[row][col] = 'O'
            break
        except ValueError:
            print("Por favor, digite um número válido!")

def make_list_of_free_fields(board):
    # A função navega pelo tabuleiro e constrói uma lista de todas as casas livres; 
    # a lista consiste em tuplas, enquanto cada tupla é um par de números de linha e coluna.
    free_fields = []
    for i in range(3):
        for j in range(3):
            if board[i][j] not in ['X', 'O']:
                free_fields.append((i, j))
    return free_fields

def victory_for(board, sign):
    # A função analisa o estado da placa a fim de verificar se 
    # o jogador usando 'O's ou 'X's ganhou o jogo
    
    # Verificar linhas
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == sign:
            return True
    
    # Verificar colunas
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] == sign:
            return True
    
    # Verificar diagonais
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True
    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True
    
    return False

def draw_move(board):
    # A função desenha o movimento do computador e atualiza o tabuleiro.
    free_fields = make_list_of_free_fields(board)
    
    if free_fields:
        # Escolher uma posição aleatória entre as livres
        move_index = randrange(len(free_fields))
        row, col = free_fields[move_index]
        board[row][col] = 'X'

# Inicializar o tabuleiro com números de 1 a 9
board = [[str(i*3 + j + 1) for j in range(3)] for i in range(3)]

# Primeira jogada do computador (no centro - posição 5)
board[1][1] = 'X'

# Loop principal do jogo
while True:
    display_board(board)
    
    # Verificar se o computador venceu
    if victory_for(board, 'X'):
        print("Computador venceu!")
        break
    
    # Verificar empate
    free_fields = make_list_of_free_fields(board)
    if not free_fields:
        print("Empate!")
        break
    
    # Jogada do usuário
    enter_move(board)
    display_board(board)
    
    # Verificar se o usuário venceu
    if victory_for(board, 'O'):
        print("Você ganhou!")
        break
    
    # Verificar empate após jogada do usuário
    free_fields = make_list_of_free_fields(board)
    if not free_fields:
        print("Empate!")
        break
    
    # Jogada do computador
    draw_move(board)