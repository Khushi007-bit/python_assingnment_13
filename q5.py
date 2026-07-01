import numpy as np
#using Random array
print("1D array of 10 random numbers betn 0 and 1:")   #using np.random.rand().
ar1=np.random.rand(10)
print(ar1)
print("\n3x3 matrix of random number:")
ar2=np.random.rand(3,3)
print(ar2)
print("2D array(4x5)of random integer betn 10 and 50:")
ar3=np.random.randint(10,50,(4,5))
print(ar3)