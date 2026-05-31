import pandas as pd
import numpy as np
def normalize(df):
    	ndf = df.copy()
    	num_cols = ndf.select_dtypes(include="number").columns[:12]
    	ndf[num_cols] = ndf[num_cols].astype(float)

    	col_sums = ndf[num_cols].sum()
    	average = col_sums.mean()

    	ndf[num_cols] = ndf[num_cols].div(col_sums) * average
    	return ndf
