#insert in 2d array

import numpy as np
arr=np.array([[10,20],[40,50]])
print(arr)

#insert a new row at index 1
new_arr=np.insert(arr,1,[5,6],axis=1)
print(new_arr)