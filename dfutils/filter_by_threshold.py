import pandas as pd
import numpy as np

def filter_by_threshold(df, x):  # DataFrame df, number x
    ndf = df.copy()
    removal_count = 0

    for row in ndf.index.copy():
        count = 0

        for col in ndf.columns:
            if ndf.loc[row, col] < x:
                count += 1

        if count > 1:
            ndf = ndf.drop(row)

        removal_count += 1

    print(removal_count)
    return ndf
