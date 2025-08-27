#change all the dimensions into one array
#multidimensional array to 1d array
import numpy as np
arr_2d = np.array([[2,3,4,5],[5,6,7,8]])
print(arr_2d.ravel())
print(arr_2d.flatten())