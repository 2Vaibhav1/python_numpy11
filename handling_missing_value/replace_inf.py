import numpy as np
arr1 = np.array([1,2,np.inf,5,np.inf])
print(np.isinf(arr1))
cleaned_Arr = np.nan_to_num(arr1, posinf=1000, neginf=-1000)
print(cleaned_Arr)