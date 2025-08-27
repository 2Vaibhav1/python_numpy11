"""
to remove element from the 2d array, at that time  we will define axis
"""
import numpy as np
arr = np.array([[3,4,5],[0,9,60]])
print(arr)
new_arr = np.delete(arr,0,axis=0)
print(new_arr)
new_Arr1 = np.delete(arr,0,axis=1)
print(new_Arr1)