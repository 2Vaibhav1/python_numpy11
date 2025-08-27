#to comvert it in to 2d we will provide axis also
import numpy as np
arr = np.array([[10,20,30],[40,50,60]])
print(arr)
new_arr = np.insert(arr, 2, 100,axis=1)
new_arr = np.insert(arr, 2, 100,axis=0)
print(new_arr)
print(new_arr)