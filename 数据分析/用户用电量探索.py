import pandas as pd
data = pd.read_csv('data.csv', parse_dates=['DATA_DATE'], encoding='gbk')

data_new =pd.pivot_table(data=data, values='KWH', index='CONS_NO', columns='DATA_DATE')

def clear_(x=None):
    QL = x.quantile(0.25)
    QU = x.quantile(0.75)
    IQR = QU - QL
    x[((x > QU + 1.5 * IQR) | (x < QL - 1.5 * IQR))] = None
    return x
data_new.apply(clear_, axis=0)

feature1 = data_new.agg(['max', 'min', 'mean', 'median'], axis=1)

feature2 = data_new.diff(axis=1).agg(['max', 'min', 'mean', 'median'], axis=1)

feature3 = data_new.quantile(0.05, axis=1)

feature4 = data_new.apply(lambda x: sum(x > x.max() * 0.9), axis=0)

feature = pd.concat([feature1, feature2, feature3, feature4], axis=0)

feature.to_csv('feature.csv')

