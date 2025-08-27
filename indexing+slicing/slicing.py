#extracting subset of data from dataset
#give start, stop(excluded), step
import numpy as np
arr = np.array([50,80,90,100,30])
print(arr[1:5]) #index 1 to 4
print(arr[:4]) # index 0 to 3
print(arr[::2]) #every second element
print(arr[::-1]) #reverse the array

