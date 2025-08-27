"""
reshape(rows, columns) specify new shape
if dimension match
-------------------------------
reshaping does not create copy it only gives the view of data

"""
import numpy as np
arr = np.array([10,20,30,40,50,60,70,90])
arr_reshape = arr.reshape(8,1)
print(arr_reshape)