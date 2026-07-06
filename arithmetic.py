import numpy as np
#Scalar Arithmetic
array = np.array([1,2,3])
print(array+1)
print(" ")
print(array-1)
print(" ")
print(array*3)
print(" ")
print(array/3)
print(" ")
print(array ** 4)
print(" ")

#Vectorized Arithmetic

array1 = np.array([1.1,2.5,3.99])
print(np.sqrt(array1))
print(" ")
print(np.round(array1))
print(" ")
print(np.pi)
print(" ")

#TASK

radii = np.array([1,2,3])
print(np.pi * (radii) ** 2)
print(" ")

# Element wise arithmetic

array2 = np.array([1,2,3])
array3 = np.array([4,5,6])
print(array2 + array3)
print(" ")
print(array2 - array3)
print(" ")
print(array2 * array3)
print(" ")
print(array2 / array3)
print(" ")

#Comparison Operators

scores = np.array([91,80,95,88])
print(scores == 80)
print(" ")
print(scores >= 85)
print(" ")
print(scores <= 90)
print(" ")
