"""
it is used to delete a specific element from an array
np.delete(array, index,axis =none)
give new elemen

"""
import numpy as np
arr = np.array([10,20,30,40,50,60])
print(arr)
new_arr = np.delete(arr,2)
print(new_arr)