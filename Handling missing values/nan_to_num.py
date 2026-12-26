#nan_to_num(array,nan=value) default-0

import numpy as np

arr=np.array([10,20,np.nan,5,np.nan,9])
cleaned_arr=np.nan_to_num(arr, nan=100)
print(cleaned_arr)
