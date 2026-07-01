import numpy as np
try:
#ask the user how many numbers to generate
   n=int(input("R=Enter how many random number you want to generate="))
   #check if no is positive
   if n<=0:
      print("Please enter positive number:")
   else:
      #generate random integer number
      arr=np.random.randint(10,101,n)
      print("Generated Array",arr)
      #print statistices
      print("Mean=",np.mean(arr))
      print("Median=",np.median(arr))
      print("Standard Deviation=",np.std(arr))
      print("Minimum value=",np.min(arr))
      print("Maximum value=",np.max(arr))
 #reshape into 2D array if possible
      if n%2==0:
         matrix=arr.reshape(n//2,2)
         print(matrix)
 #print row wise sum
         print("\nRow wise sum=",np.sum(matrix,axis=1))
      else:
         print("Cannot reshape 2D Array!")
except ValueError:
   print("Pelase enter valid input!")     