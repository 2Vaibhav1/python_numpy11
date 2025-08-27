#it is used to join two arrays 
"""
np.concatenate((array1, array 2), axis = 0)
axis = 0 -> vertical stacking
axis = 1 -> horizontal stacking
"""
import numpy as np
arr = np.array([40,20,10,90])
arr2 = np.array([90,87,98])
new_arr = np.concatenate((arr,arr2))
print(new_arr)