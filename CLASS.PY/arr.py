# import numpy as np
# arr=np.array([1,2,3,4,5,6,7])
# print(arr[1:5])
# import numpy as np
# arr=np.array([1,2,3,4,5])
# print(arr[0])
import numpy as np
array=np.array([[['a','b','c'],['d','e','f'],['g','h','i']],
                [['j','k','l'],['m','n','o'],['p','q','r']],
                [['s','t','u'],['v','w','x'],['y','z']]])
word=array[0,0,1]+array[1,1,2]+array[2,1,2]
print(word)