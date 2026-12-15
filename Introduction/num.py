import numpy as np

temperature =np.array([32.5,31.8,33.0,35.2,36.6])
average=np.mean(temperature)
print(average)


#Creating array from python lists
#np.array([1,2,3,4])

import numpy as np
arr=np.array([0,1,2,3,4])
print(arr)


#creating array with default values
#np.zeros(shape) where the all values become 0 with is not define

import numpy as np
zeroes_array=np.zeros(3)
print(zeroes_array)

#when we want that elements to become 1 use 
# ones(shape)

import numpy as np
ones_array=np.ones((2,3))
print(ones_array)

#when we want an array to filled with specific value
#full(Shape,value)

import numpy as np
filled_array=np.full((2,2),7)
print(filled_array)

