import numpy as np


numbers =  [12, 24, 36, 48, 60]

all = np.array(numbers)
print(np.sum(all))
print(np.mean(all))
print(np.min(all))
print(all/2)

print(all.size)
print(all.shape)
print(all.ndim)
print(all.dtype)
