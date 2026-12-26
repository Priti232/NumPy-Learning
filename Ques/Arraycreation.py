#Create an Array of Ones

import numpy as np
arr=np.ones((2,3))
print(arr)

#Create an Array With a Fixed Value

import numpy as np
arr=np.full((5,4),8)
print(arr)

#Create an Array Within a Range

import numpy as np
arr=np.arange(1,10,2)
print(arr)

#Create a Descending Array
import numpy as np
arr=np.arange(10,1,-2)
print(arr)

#Generate Equally Spaced Numbers
import numpy as np
arr=np.linspace(10,20,5)
print(arr)

#Create an Identity Matrix
import numpy as np
arr=np.eye(3)
print(arr)

#Create an Offset Diagonal Matrix
import numpy as np
matrix = np.eye(3, 5, k=2)

print(matrix)