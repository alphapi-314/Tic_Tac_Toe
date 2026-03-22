import random
import sys
import numpy as np
import pygame

a = []
b = []
A = 640
M = random.randint(0,255)
N = random.randint(0,255)
O = random.randint(0,255)
m = random.randint(0,255)
n = random.randint(0,255)
o = random.randint(0,255)


line = (M,N,O)
width = 20
rows = 3
columns = 3

board = np.zeros((rows,columns) , dtype = np.int64)
l = ['Player', 'Bot']
m = [[0,0],[0,1],[0,2],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2]]
win = 0
 
chance = random.choice(l)
        
def wins():
    for i in range(3):
        if board[i][0] == board[i][1] and board[i][0] == board[i][2]:
            if board[i][0] == 1:
               win = 'Player'
            elif board[i][0] == 2:
                win = 'Bot'
        if board[0][i] == board[1][i] and board[0][i] == board[2][i]:
            if board[0][i] == 1:
                win = 'Player'
            elif board[0][i] == 2:
                win = 'Bot'
    if board[0][0] == board[1][1] and board[0][0] == board[2][2]:
            if board[0][0] == 1:
               win = 'Player'
            elif board[0][0] == 2:
                win = 'Bot'
    elif board[0][2] == board[1][1] and board[0][2] == board[2][0]:
            if board[0][2] == 1:
               win = 'Player'
            elif board[0][2] == 2:
                win = 'Bot'

def checkwin():
    global b
    for i in range(3):
        if board[i][0] == board[i][1] or board[i][0] == board[i][2] or board[i][1] == board[i][2]:
            if board[i][0] == board[i][1] and board[i][0] != 0 and board[i][2] == 0:
                b = [i,2]
                break
            if board[i][0] == board[i][2] and board[i][0] != 0 and board[i][1] == 0:
                b = [i,1]
                break
            if board[i][2] == board[i][1] and board[i][1] != 0 and board[i][0] == 0:
                b = [i,0]
                break
        
        if board[0][i] == board[1][i] or board[0][i] == board[2][i] or board[1][i] == board[2][i]:
            if board[0][i] == board[1][i] and board[0][i] != 0 and board[2][i] == 0:
                b = [2,i]
                break
            if board[0][i] == board[2][i] and board[0][i] != 0 and board[1][i] == 0:
                b = [1,i]
                break
            if board[2][i] == board[1][i] and board[2][i] != 0 and board[0][i] == 0:
                b = [0,i]
                break
        
        if board[0][0] == board[1][1] or board[0][0] == board[2][2] or board[1][1] == board[2][2]:
            if board[0][0] == board[1][1] and board[0][0] != 0 and board[2][2] == 0:
                b = [2,2]
                break
            if board[0][0] == board[2][2] and board[0][0] != 0 and board[1][1] == 0:
                b = [1,1]
                break
            if board[2][2] == board[1][1] and board[1][1] != 0 and board[0][0] == 0:
                b = [0,0]
                break
        
        if board[0][2] == board[1][1] or board[0][2] == board[2][0] or board[1][1] == board[2][0]:
            if board[0][2] == board[1][1] and board[0][2] != 0 and board[2][0] == 0:
                b = [2,0]
                break
            if board[0][2] == board[2][0] and board[2][0] != 0 and board[1][1] == 0:
                b = [1,1]
                break
            if board[2][0] == board[1][1] and board[1][1] != 0 and board[0][2] == 0:
                b = [0,2]
                break
    else:
        b = random.choice(m)
    return b
        

i = 0
while i != 9 and True:
    print(board)
    if chance == "Player":
        a = eval(input('Enter the position of your move [x,y] 0-2 :'))
        if a not in m:
            print('Block already occupied, please try again :')
            continue
        else:
            board[a[0]][a[1]] = 1
            m.remove(a)
            chance = 'Bot'
    else:
        if i < 3:
            b = random.choice(m)
        else:
            b = checkwin()
        board[b[0]][b[1]] = 2
        m.remove(b)
        chance = 'Player'
    wins()
    if win == 'Player':
        break   
    elif win == 'Bot':
        break
    print('     ')
    print('     ')
    i += 1

print(board)

if win == 'Player':
    print('You Won')  
elif win == 'Bot':
    print('You Lose')
else:
    print("It's Draw")
    
        
    