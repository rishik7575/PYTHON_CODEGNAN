# # NUMPY --> numerical python

# # it is an python library which is used to do mathematical operations efficiently
# # ND array(N-Dimensional array) (vectors)

# # import numpy as np
# # numbers =np.array([10,20,30,40])
# # result=numbers*2
# # print(result)

# # why is numpy better

# # faster numerical computations
# # supports vectorized operations
# # used for ml model calculations

# # creating Numpy arrays
# # 1D array
# # import numpy as np
# # arr=np.array([10,20,30,40,50])
# # print(arr)
# # print(arr.ndim)
# # print(arr.shape)
# # print(arr.dtype)



# # 2D ARRAY

# # import numpy as np

# # arr = np.array([
# #     [10, 20, 30, 40, 50],
# #     [12, 34, 55, 77,35]
# # ])

# # print(arr)
# # print(arr.ndim)
# # print(arr.shape)
# # print(arr.dtype)
# # print(arr.size)

# #  special Numpy array creation
# # this functions are frequently used in ml and dl
# # np.zeros()



# # import numpy as np
# # arr=np.ones((2,3))
# # print(arr)

# # np.full() - creates an array containing a constant value

# # import numpy as np
# # arr= np.full((2,3),7)
# # print(arr)


# # np.eye() - creates an identity matrix matrix operations and linear algebra
# # an identity matrix contains 1 on the main diagonal and 0 everywhere else


# # Nimpy random Module

# # random number generation is important in ml because models often use random 
# # initilization, shuffling,sampling
# # random() - generates random floating point values b/w 0 and 1

# # uniform() - it generates random values within a specified range 

# # choice() - it generates random numbers following a standard normal distribution
# # mean =0, sd=1
# # seed() - makes random results reproucible

# import numpy as np

# a=np.array([
#     [10,20,30],
#     [40,50,60],
#     [70,80,90]
# ])
# print(np.sum(a,axis=0))



