"""
splitting is used to split the array in to different portions
for example:-
np.split() for dividing array in to equal parts
np.vsplit() for splitting array vertically
np.hsplit() for splitting array horizontally

"""
import numpy as np
arr = np.array([10,20,30,40,50,60])
print(np.split(arr,2))
arr1 = np.array([10,20,30,40,50,60])
print(np.hsplit(arr1,2))
arr2 = np.array([10,20,30,40,50,60])
print(np.vsplit(arr2,2)) #will give u error because vsplit only works on arrays of 2 or more dimensions