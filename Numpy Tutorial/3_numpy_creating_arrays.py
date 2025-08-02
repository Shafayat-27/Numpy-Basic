import numpy as np
# you can pass a list
arr = np.array([1, 3, 5, 7])
print(arr)
print(type(arr))

# you can pass a tuple
arr2 = np.array((1, 3, 5, 7))
print(arr2)
print(type(arr2))

# 0-dimensional numpy array
a = np.array(42)
print(a)

# 1-dimensional numpy array
b = np.array([2, 4, 6, 8])
print(b)

# 2-dimensional numpy array
# it has two 1-D arrays in it
c = np.array([[1, 2, 3], [4, 5, 6]])
print(c)

# 3-dimensional numpy array
# it has two 2-D arrays in it
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(d)

# Check Number of Dimensions?
# NumPy Arrays provides the ndim attribute that returns an integer that tells us how many dimensions the array have.
print("The dimension of numpy array 'd' is:",d.ndim)

# Higher Dimensional Arrays?
# An array can have any number of dimensions.
# When the array is created, you can define the number of dimensions by using the ndmin argument.
e = np.array([1, 2, 3, 4], ndmin=5)
print(e)
print('number of dimensions :', e.ndim)
# In this array the innermost dimension (5th dim) has 4 elements, the 4th dim has 1 element that is the vector, the 3rd dim has 1 element that is the matrix with the vector, the 2nd dim has 1 element that is 3D array and 1st dim has 1 element that is a 4D array.