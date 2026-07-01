import numpy as np
#create 4x4 matrices of random integer betn 1 and 100
print("The 4x4 matrices of random integer betn 1 and 100:")
arr1=np.random.randint(1,100,(4,4))
print(arr1)
#print shape
print("Shape of matrices=",arr1.shape)
#dimension
print("Dimension of matrices=",arr1.ndim)
#total number of element(size)
print("Size of matrices=",arr1.size)
#data type
print("Datatype of matrices=",arr1.dtype)
#maximum and minimum value
print("Maximum value=",arr1.max())
print("Minimum value=",arr1.min())