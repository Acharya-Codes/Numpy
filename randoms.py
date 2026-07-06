import numpy as np

rng = np.random.default_rng(seed = 1) # Same use as the seed in minecraft world generation
print(rng.integers(low = 1,high = 7, size = (3,2)))
print(" ")

print(np.random.uniform(low = -1, high = 1, size = (3,2))) # Generates a random floating (decimal) number between the ranges we provide
print(" ")

array = np.array([1,2,3,4,5])
rng = np.random.default_rng()
rng.shuffle(array) # To shuffle an array
print(array)
print(" ")

fruits = np.array(["Apple","Orange","Banana","Coconut"])
furit = rng.choice(fruits, size = (3,2)) # For choice making
print(fruit)