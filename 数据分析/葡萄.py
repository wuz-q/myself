import pandas as pd
wine = pd.read_csv('wine.csv', encoding='gb18030')

print(wine.isnull().sum())

wine_class = wine['Class'].value_counts()
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False
plt.pie(wine_class, labels=wine_class.index, autopct='%.2f%%')
plt.title('各红酒类别占比图')
plt.show()

wine_data = wine.iloc[:, 1:14]
wine_label = wine.iloc[:, 0]

from sklearn.model_selection import train_test_split
wine_train, wine_test, wine_trine_label, wine_test_label = train_test_split(
    wine_data, wine_label, test_size=0.2, random_state=42
)

from sklearn.cluster import KMeans
kmeans = KMeans(n_clusters=3, random_state=123).fit(wine_train)

from sklearn.metrics import fowlkes_mallows_score
score = fowlkes_mallows_score(wine_trine_label.tolist(), kmeans.labels_)
print('wine数据集的类中心为3时，其FMI的评估分值为：%f'%score)

for i in range(2, 11):
    kmeans = KMeans(n_clusters=i, random_state=123).fit(wine_train)
    score = fowlkes_mallows_score(wine_trine_label, kmeans.labels_)
    print('wine数据聚%d类FMI评价分值为：%f' % (i, score))


