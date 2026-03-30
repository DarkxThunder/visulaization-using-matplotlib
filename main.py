import matplotlib.pyplot as plt
import numpy as np

months = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
facecream = np.array([2500,2630,2140,3400,3600,2760,2980,3700,3540,1990,2340,2900])
facewash = np.array([1500,1200,1340,1130,1740,1555,1120,1400,1780,1890,2100,1760])
toothpaste = np.array([5200,5100,4550,5870,4560,4890,4780,5860,6100,8300,7300,7400])
bathingsoap = np.array([9200,6100,9550,8870,7760,7490,8980,9960,8100,10300,13300,14400])
shampoo = np.array([1200,2100,3550,1870,1560,1890,1780,2860,2100,2300,2400,1800])
moisturizer = np.array([1500,1200,1340,1130,1740,1555,1120,1400,1780,1890,2100,1760])

plt.plot(months, facecream, marker='o')
plt.plot(months, facewash, marker='o')
plt.plot(months, toothpaste, marker='o')
plt.plot(months, bathingsoap, marker='o')
plt.plot(months, shampoo, marker='o')
plt.plot(months, moisturizer, marker='o')
plt.show()