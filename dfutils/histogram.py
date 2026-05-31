import matplotlib.pyplot as plt
import numpy as np

def histogram(x, y):  # array x, string y
    plt.figure()

    counts, bins, _ = plt.hist(x, bins=20)
    bin_centers = 0.5 * (bins[1:] + bins[:-1])
    plt.plot(bin_centers, counts, color='red', linewidth=2)

    plt.title(y)
    plt.xlabel("value")
    plt.ylabel("count")

    plt.show()
