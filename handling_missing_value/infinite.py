#np.isinf(array) eg 10^100
#1/0

import numpy as np
arr1 = np.array([1,2,np.inf,5,np.inf])
print(np.isinf(arr1))