import numpy as np
prices=np.array([10,20,30,40])
discount=10 

final_prices=prices-(prices*discount/100)
print(final_prices)

#how numpy handles array of different different shapes
 #1. Matching dimensions
 #2. Expandiing single elements
 #3. Incompatible shapes
 
