import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
def log(a):
    return np.log10(a+1)
def start_histogram(all_data, bins=30):
    	plt.figure()
    	bin_edges = np.histogram_bin_edges(all_data, bins=bins)
    	return bin_edges
def add_histogram(x, bins, label):
    	counts, _ = np.histogram(x, bins=bins)
    	bin_centers = 0.5 * (bins[1:] + bins[:-1])
    	plt.plot(bin_centers, counts, linewidth=2, label=label)
def finish_histogram(title=None):
    	if title:
        	plt.title(title)
    	plt.xlabel("value")
    	plt.ylabel("count (log)")
    	plt.legend()
    	plt.show()

def multiline_histogram(df):
    	all_data = np.concatenate([
        	log(df.iloc[:, i]) for i in range(12)
    	])
    	bins = start_histogram(all_data, bins=30)
    	for i in range(12):
        	add_histogram(
            	log(df.iloc[:, i]),
            	bins,
            	df.columns[i]
        	)
    	finish_histogram()
