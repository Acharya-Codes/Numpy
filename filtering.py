import numpy as np
ages = np.array([21,19,18,20,16],[22,15,25,30,60])
teens = ages[ages < 18]
print(teens)
print(" ")
case1 = ages[ages >= 20 & ages <=25]
print(case1)
print(" ")
case2 = ages[ages > 25]
print(case2)
print(" ")

# Using where to preserve the shape of an array when we filter!!

adults = np.where(ages >= 18 , ages, 0)
print(adults)
print(" ")
# Note that where function is slower than boolean indexing

