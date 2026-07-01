import numpy as np
#create a 1D array of 20 random integer betn 1 and 50
print("One Dimension array:")
ar=np.random.randint(1,50,20)   #using  np.random.randint()
print(ar)
#reshape into 4x5 matrix
matrix=ar.reshape(4,5)
print("\n4x5 matrix=",matrix)
#print sum,mean,standard deviation
print("\nSum of element in matrix=",np.sum(matrix))
print("\nmean of matrix=",np.mean(matrix))
print("\nStandard deviation of matrix=",np.std(matrix))
#print maximum value in each row
print("\nMaximum value=",np.max(matrix,axis=1))