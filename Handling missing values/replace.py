#p.isinf(array)10*1000
#1/0

import numpy as np

arr=np.array([10,20,-np.inf,np.inf,30])
print(np.isinf(arr))

cleaned_arr=np.nan_to_num(arr,posinf=1000,neginf=-1000)
print(cleaned_arr)