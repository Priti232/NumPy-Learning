"""
vertically
horizontally

vstack()- row wise
hstack()-column wise    
   
 """
 
import numpy as np
arr=np.array([10,20,30])

arr1=np.array([40,50,60])
print(np.vstack((arr,arr1)))
print(np.hstack((arr,arr1)))