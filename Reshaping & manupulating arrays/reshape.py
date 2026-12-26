#without changing the data we change the dimension 
#reshape(rows,column) specify new shape if dimensions match
#reshaping doesnot create a copy it returns a view

import numpy as np
arr=np.array([10,20,30,40,50,60])
reshaping_arr=arr.reshape(2,3)
print(reshaping_arr)