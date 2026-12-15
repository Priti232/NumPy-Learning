#If you want to store large amount of data to store then use array

mark1=85
mark2=69
mark3=65
mark4=65
mark5=89

marks=[90,63,56,67,89,43]
#This is the use of array 

#one-dimensional array -Which is stored in one dimension in row

import numpy as np
ar_1d=np.array([10,20,30,40,50])

print(ar_1d)

#Two-dimension array - which we store values in two dimension row and column

import numpy as np
arr_2d=np.array([[1,2,3],
                 [2,3,4],
                 [5,6,7]])

print(arr_2d)

#multi-dimensional array-more than two dimensions


import numpy as np
matrix =np.array([[1,2,3],[4,5,6]])
print(matrix)