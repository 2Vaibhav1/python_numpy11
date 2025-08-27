"""
stacking is defined as adding multiple arrays 
can be done in two ways:
1. vertically
vstack() row wise
2. horizontally
hstack() column wise

"""

import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
print(np.vstack((arr1,arr2)))
print(np.hstack((arr1,arr2)))