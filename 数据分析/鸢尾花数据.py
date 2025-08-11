# (1)读取数据文件iris.csv,储存为数据框iris,并将数据从左到右列名称依次修改为
# 'sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'class'
import pandas as pd
iris = pd.read_csv('iris.csv', header=None)
iris.columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'class']
# 2)将数据框iris中‘petal_length’列的第0行至第9行设置为缺失值
iris.loc[0:9, 'petal_length'] = None
# 3）将数据框iris中‘petal_length’列的缺失值全部替换为1.0
iris['petal_length'].fillna(1.0, inplace=True)
# 4)删除iris中‘class’列
del iris['class']
# 5）将数据框iris的前三行设置为缺失值
iris.iloc[0:3, :] = None
# 6）删除数据框iris中存在缺失值的行
iris.dropna(how='any', inplace=True)
# 7）重新设置数据框iris的行索引
iris.reset_index(drop=True, inplace=True)
# 8）将数据框iris保存到当前工作路径下并命名为iris_new.csv
iris.to_csv('iris_new.csv')