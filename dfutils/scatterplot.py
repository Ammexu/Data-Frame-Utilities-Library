import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
def scatterplot(x,y,a,b):#array x, array y, string a, string b
    	plt.figure()
    	plt.scatter(x,y)
    	plt.xlabel(a)
    	plt.ylabel(b)
    	plt.show()	
