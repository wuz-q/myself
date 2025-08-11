

# pip install pandas
import pandas as pd

# 一维数据
# one_d = pd.Series(['a','b','c','d'])
# print(one_d)

# 二维数据
two_d = pd.DataFrame({
    '学号': ['A2', 'A3'],
    '姓名': ['刘二', '张三'],
    '语文': ['68', '68'],
})
print(two_d)

