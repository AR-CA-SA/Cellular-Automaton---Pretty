from board import create_board, transform_base_rule, transform_proc_rule, gradient_transformation
import numpy as np
from numpy import ndarray
from matplotlib import image
import matplotlib.pyplot as plt
from colorsterminal import bcolors
import matplotlib.animation as animation


def animate(currentBoard:ndarray, oldboard:ndarray, color:str):

     
    fig, (ax1,ax2)= plt.subplots(ncols=2)

    ax1.set_xticks([])
    ax1.set_yticks([])

    ax2.set_xticks([])
    ax2.set_yticks([])
   
    img = ax1.imshow(currentBoard, cmap=color,animated= True)
    ax2.imshow(oldboard, cmap=color, label = "old board")

    def update(frame):
        
        nonlocal currentBoard
        currentBoard = transform_base_rule(currentBoard)
        img.set_data(currentBoard)
        return [img]

    ani = animation.FuncAnimation(
        fig,
        update,
        frames = 200,
        interval = 8,
        blit = True
    )


    plt.show()