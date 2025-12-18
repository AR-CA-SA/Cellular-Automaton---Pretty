from board import create_board, transform_base_rule, gradient_board
import numpy as np
import matplotlib.pyplot as plt
from colorsterminal import bcolors
import matplotlib.animation as animation
import asyncio
from animate import animate

# currentBoard = create_board(length=50,width=50,density=0.3,plot=True)

# oldboard = currentBoard



# animate(currentBoard=currentBoard,oldboard=oldboard)

board_c = gradient_board(width=50,length=50,plot=True)
oldboard = board_c
animate(currentBoard=board_c, oldboard=oldboard, color ="BuPu")









# x = np.random.choice(np.arange(0,2, dtype = np.int32), size=(4,4))
# padded = np.pad(x,pad_width=1,constant_values=0,mode='constant')
# print(x.shape)
# print(padded.shape)

# paddedTwo = padded[:-1,:-1]
# paddedOne = padded[1:,1:]


# fig, (ax1,ax2,ax3,ax4)  = plt.subplots(ncols =4)




# ax1.set_xticks([])
# ax1.set_yticks([])

# ax2.set_xticks([])
# ax2.set_yticks([])

# ax3.set_xticks([])
# ax3.set_yticks([])

# ax4.set_xticks([])
# ax4.set_yticks([])


# slice = padded[:,:]
# print(padded[:])
# ax2.imshow(paddedTwo ,cmap='Reds' )
# ax4.imshow(padded,cmap='Reds')
# ax3.imshow(x,cmap = 'grey_r')
# ax1.imshow(slice , cmap='Reds')
# print(x)
# print(padded)
# plt.show()