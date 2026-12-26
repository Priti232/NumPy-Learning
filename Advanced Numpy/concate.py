# add the array us concatenate
# np.ocncatenate((array1,array2),axis=0)
#axis 0>vertical stacking
#axis 1> horizontal stacking

import numpy as np
arr=np.array([10,20,30])
arr1=np.array([4,5,6])

new_arr=np.concatenate((arr,arr1))
print(new_arr)