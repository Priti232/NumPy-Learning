#   Creating sequence of number in numpy
#arange()
#arange(start,stop,step)
#thats how range function we use in python it works like that we use arange function in numpy

import numpy as np
arr=np.arange(1,10,2)
print(arr)

#creating identity matrix 
#identity matrix is which there us one on the digonal and all is 0
#eye(size) size=size of the matrix

import numpy as np
identity_matrix=np.eye(3)
print(identity_matrix)