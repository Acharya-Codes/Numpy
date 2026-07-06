import numpy as np
# To use broadcasting there are two rules
#1. The dimensions have the same size
#2. One of the dimensions has the size 1

array1 = np.array([1,2,3,4])
array2 = np.array([1],[2],[3],[4])

print(array1 + array2) # Works cuz one of the dimensions is 1
