import random as rd
import numpy as np
from numpy import ndarray
import matplotlib.pyplot as plt

def create_board(density:float, plot:bool, length:int, width:int) -> ndarray:
    if density < 0 or density > 1:
        print("ERROR: 'density' must be 0 <= D <= 1 : NO PLOT SHOWN")
        return np.zeros((0,0))
    else:
        if plot == True:
            randBoard = np.random.choice(np.arange(0,2, dtype=np.int32), size = (length,width), p = [density,1-density])
            fig, ax = plt.subplots()
            ax.set_xticks([])
            ax.set_yticks([])
            plt.imshow(randBoard, cmap='grey_r')
            plt.title("Board of the Cellular Automata")
            plt.show()
            return randBoard
        else:
            return np.random.choice(np.arange(0,2, dtype=np.int32), size = (length,width), p = [density,1-density])  

def gradient_board(plot:bool, length: int , width: int):
 

    if plot ==True:
            
        randBoard = np.random.choice(np.arange(0,3, dtype=np.int32), size = (length,width))
        fig, ax = plt.subplots()
        ax.set_xticks([])
        ax.set_yticks([])
        plt.imshow(randBoard, cmap='grey_r')
        plt.title("Board of the Cellular Automata")
        plt.show()
    else:
        randBoard = np.random.choice(np.arange(0,3, dtype=np.int32), size = (length,width))
    return randBoard


def __neighbours(board:ndarray, pos_x:int,pos_y:int)-> int:

    #left-top corner
    result =  [board[pos_x + (-1)][pos_y + (-1)] +
    board[pos_x + (-1)][pos_y + (0)] + board[pos_x + (-1)][pos_y + (1)]
    + board[pos_x + (0)][pos_y + (-1)] + board[pos_x + (0)][pos_y + (1)]
    + board[pos_x + (1)][pos_y + (-1)] + board[pos_x + (1)][pos_y + (0 )]
    +board[pos_x + (1)][pos_y + (1)]]
    return result[0]

def gradient_transformation(board:ndarray) ->ndarray:
    padded = np.pad(board,pad_width=1,constant_values=0,mode="constant")
    new_board = padded.copy()
    for i in range(1, board.shape[0]+1):
        for j in range(1,board.shape[1]+1):
            n = __neighbours(board=padded,pos_x=i,pos_y=j) 
            if padded[i,j] == 1:
                if n == 24 or n== 7 or n == 3:
                    new_board[i,j] = 2
 
            elif padded[i,j] == 2:
                if  n == 12 or n == 8  or n== 6 or n ==3 or n == 1 or n == 5 or n == 9 or n ==11:
                    new_board[i,j] = 0
            else:
                if n == 24 or n ==12 or n ==8 or n == 4 or n == 2:
                    new_board[i,j] = 0

    return new_board[1:-1,1:-1]



def transform_base_rule(board:ndarray) -> ndarray:
    padded = np.pad(board,pad_width=1,constant_values=0,mode="constant")
    new_board = padded.copy()
    for i in range(1, board.shape[0]+1):
        for j in range(1,board.shape[1]+1):
            n = __neighbours(board=padded,pos_x=i,pos_y=j) 
            if padded[i,j] == 1:
                if n == 0 or n == 1:
                    new_board[i,j] = 0 
                elif n == 2 or n == 3:
                    new_board[i,j] = 1
                elif n > 3:
                    new_board[i,j] = 0
            else:
                if n == 3:
                    new_board[i,j] = 1

    return new_board[1:-1,1:-1]



def transform_proc_rule(board:ndarray) -> ndarray:
    padded = np.pad(board,pad_width=1,constant_values=0,mode="constant")
    new_board = padded.copy()
    for i in range(1, board.shape[0]+1):
        for j in range(1,board.shape[1]+1):
            n = __neighbours(board=padded,pos_x=i,pos_y=j) 
            if padded[i,j ] == 1:
                if n == 0 or n == 1 or n == 4 or n ==5 or n == 6 or n==7 or n== 8:
                    new_board[i,j] = 0
            else:
                if n  == 3:
                    new_board[i,j] = 1

    return new_board[1:-1,1:-1]


#quick check
# for i in range(1, board.shape[0]+1):
#     for j in range(1,board.shape[1]+1):
#         print(padded[i][j], end = " ")
#     print("")
# print(padded)  