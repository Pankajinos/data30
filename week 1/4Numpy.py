import numpy as np
import pandas as pd
mat = np.arange(1,10).reshape(3,3)
print(mat)


#------------------------------------------------------------------
mean = 2
st_dev = 0.5
randoms = np.random.normal(mean,st_dev,100)
print(randoms)
print("Mean:", np.mean(randoms))
print("Standard Deviation:", np.std(randoms))
