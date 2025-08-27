#np.isnan(array)
import numpy as np
arr1 = np.array([1,2,3,np.nan,5,np.nan])
print(np.isnan(arr1))
# we can not compare nan values directly