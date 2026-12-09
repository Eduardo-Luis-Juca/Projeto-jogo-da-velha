

casa = 0
board = [ ]
for i in range(3):
    row =[]
    for j in range(3):
        casa +=1
        row.append(casa)
    board.append(row)
board[1][1] = "X" 

    
def display_board(board):
   for row in board:
       linha = "|"
       for casa in row:
           linha += f"   {casa}   |"
       print("+-------+-------+-------+")
       print(linha)
   print("+-------+-------+-------+")
      

def enter_move(board):
    numeros_validos = [1,2,3,4,5,6,7,8,9]
    numero_escolhido = int(input("escolha um número válido:"))
    while True:
        if numero_escolhido not in numeros_validos:
            numero_escolhido = int(input("escolha um número válido:"))
            continue
        if numero_escolhido % 3 == 0:
            linha = (numero_escolhido  // 3) - 1
            coluna = (numero_escolhido % 3) + 2
        else:
            linha = numero_escolhido  // 3
            coluna = numero_escolhido % 3 - 1
        if board[linha][coluna] == "X" or board[linha][coluna] == "O":
                print("Essa casa está ocupada.")
                numero_escolhido = int(input("escolha um número válido:"))
                continue
        
        else:
            board[linha][coluna] = "O"
            break
       
def make_list_of_free_fields(board):
    numeros_livres = [1,2,3,4,5,6,7,8,9]
    casas_livres = []
    
    for i, row in enumerate(board):
        for j, casa in enumerate(row):
            if casa in numeros_livres:
                casas_livres.append((i,j))
    return casas_livres    
        



def victory_for(board, sign):
    victory_1 = "O jogador venceu."
    victory_2 = "O computador venceu."
    
    for row in board:
       if row[0] == sign and row[1] == sign and row[2] == sign:
            if sign == "X":
                return victory_2
            if sign == "O":
                return victory_1
    for coluna in range(3):
        if board[0][coluna] == sign and board[1][coluna]==sign and board[2][coluna]==sign:
            if sign == "X":
                return victory_2
            if sign == "O":
                return victory_1
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign or board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
            if sign == "X":
                return victory_2
            if sign == "O":
                return victory_1
    return None
    

           


def draw_move(board):
    from random import choice
    casas_livres = make_list_of_free_fields(board)
    casa_escolhida = choice(casas_livres)
    a,b = casa_escolhida
    board[a][b] = "X"


    
def vitoria_ou_empate(board):
    empate = "Nenhum jogador venceu."
    sem_casas_livres = make_list_of_free_fields(board)
    possivel_empate = not sem_casas_livres 
    vitoria_computador = victory_for(board,"X")
    vitoria_jogador = victory_for(board,"O")
    if vitoria_computador != None:
        return vitoria_computador
    if vitoria_jogador != None:
        return vitoria_jogador
    if vitoria_computador == None and vitoria_jogador == None and possivel_empate:
        return empate
    if vitoria_computador == None and vitoria_jogador == None and not possivel_empate:
        return True

    
             
display_board(board)
enter_move(board)
resultado = vitoria_ou_empate(board)   
if resultado == True:
    draw_move(board)
    resultado = vitoria_ou_empate(board)
display_board(board)

while resultado:
   enter_move(board)
   resultado = vitoria_ou_empate(board)
   if resultado != True:
       break
   draw_move(board)
   resultado = vitoria_ou_empate(board)
   if resultado != True:
       display_board(board)
       break
   display_board(board)


if resultado == "Nenhum jogador venceu.":
    print("empate.")
if resultado == "O jogador venceu.":
    print(resultado)
if resultado == "O computador venceu.":
    print(resultado)
    

    
    
 



