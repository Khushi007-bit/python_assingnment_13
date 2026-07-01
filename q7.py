import numpy as np
#create two 3x3 matrices
A=np.array([[1,2,3],[4,5,6],[7,8,9]])
B=np.array([[9,8,7],[6,5,4],[3,2,1]])
print("Matrix 1=",A)
print("Matrix 2=",B)
#matrix addition
print("Addition=",A+B)
#matrix multiplication (@ or np.dot)
print("Multiplication using np.dot",np.dot(A,B))
#Element wise multiplication
print("Multiplication=",A*B)