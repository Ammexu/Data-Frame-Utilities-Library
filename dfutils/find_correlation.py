import pandas as pd

def find_correlation(a, b):
    c = pd.Series([x for x, y in zip(a, b) if not (pd.isna(x) or pd.isna(y))])
    d = pd.Series([x for x, y in zip(b, a) if not (pd.isna(x) or pd.isna(y))])

    if len(c) <= 1:
        return [float('-inf'), float('-inf'), len(c)]  # [pearson, spearman, n]

    return [
        c.corr(d, method='pearson'),
        c.corr(d, method='spearman'),
        len(c)
    ]
