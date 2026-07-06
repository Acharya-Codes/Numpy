import numpy as np
array = np.array([1,2,3,4,5],[6,7,8,9,10])
print(np.sum(array))
print(" ")
print(np.mean(array))
print(" ")
print(np.std(array)) # std for standard deviation
print(" ")
print(np.var(array)) #var for variance
print(" ")
print(np.min(array))
print(" ")
print(np.max(array))
print(" ")
print(np.sum(array,axis=0))
print(" ")
print(np.sum(array,axis=1))