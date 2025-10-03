import numpy as np
import stats
from statistics import variance, stdev
import matplotlib.pyplot as p

# Exercise 1
speed = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
mean = np.mean(speed) ; print ("Mean is :",round(mean,2))
med = np.median(speed) ; print ("Median is :", med)
mode = stats.mode(speed) ; print ("Mode is :", mode)

# Exercise2
age = np.array([5,31,43,48,50,41,7,11,39,80,82,32,2,8,6,25,36,27,61,31])
percentile = np.percentile(age,90)
print(percentile)

# Exercise 3
x = np.random.uniform(0.0, 5.0, 10000)
p.hist(x,100)
p.show()
