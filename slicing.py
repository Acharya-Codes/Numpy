import numpy as np
array = np.array([1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16])
print(" ")
#print([start:stop:step])
print(array[0])
print(" ")
print(array(0:4:1))
print(" ")
print(array[-1::])
print(" ")
print(array[::-1])
print(" ")

#Coloumn selection

print(array[;,0])
print(" ")
print(array[:,1:])
print(" ")
print(array[:,::2])
print(" ")

#Both row and column selection

print(array[0:2,0:2])
print(" ")
print(array[0:2,2:4])
print(" ")
print(array[2:4,0:2])
print(" ")
print(array[2:4,2:4])
print(" ")