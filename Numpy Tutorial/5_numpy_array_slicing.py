# Slicing arrays:
# -> Slicing in python means taking elements from one given index to another given index.
# -> We pass slice instead of index like this: [start:end].
# -> We can also define the step, like this: [start:end:step].
# -> If we don't pass start its considered 0th index
# -> If we don't pass end its considered length of array in that dimension
# -> If we don't pass step its considered 

#Slice elements from index 1 to index 5 from the following array:
import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6, 7]) # 5th index is not included
print(arr[1:5])

# Slice elements from index 4 to the end of the array:
arr2 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr2[4:])

# Slice elements from the beginning to index 4 (not included):
arr3 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr3[:4])

# Negative Slicing
# -> Use the minus operator to refer to an index from the end:
# Slice from the index 3 from the end to index 1 from the end:
arr4 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr4[-3:-1]) # -1th index not included

# STEP
# Use the step value to determine the step of the slicing:
# Return every other element from index 1 to index 5:
arr5 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr5[1:5:2])

# Return every other element from the entire array:
arr6 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr6[::2])

# Slicing 2-D Arrays
# From the second element, slice elements from index 1 to index 4 (not included):
arr7 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(arr7[1, 1:4])

# From both elements, return index 2:
arr8 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(arr8[0:2, 2])

#From both elements, slice index 1 to index 4 (not included), this will return a 2-D array:
arr9 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(arr9[0:2, 1:4])