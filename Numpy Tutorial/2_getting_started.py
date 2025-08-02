# If you have Python and PIP already installed on a system, then installation of NumPy is very easy.
# Install it using this command:
# C:\Users\Your Name>pip install numpy
# If this command fails, then use a python distribution that already has NumPy installed like, Anaconda, Spyder etc.
# NumPy is usually imported under the np alias.
# alias: In Python alias are an alternate name for referring to the same thing.
import numpy as np
arr = np.array([1, 3, 5, 7, 9])
print(arr)

# Checking numpy version
# The version string is stored under __version__ attribute.
print("The version of numpy you are using is:",np.__version__)
print(type(np.__version__))