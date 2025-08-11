import pandas as pd
titanic = pd.read_csv('titanic.csv')

titanic['Survived'].sum()

import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False
sex_ = titanic['Sex'].value_counts()
plt.pie(sex_.values, labels=['Male', 'Female'], autopct='%1.1f%%', startangle=90)
plt.title('男女乘客比例饼图')
plt.show()

import numpy as np
df = titanic['fare'].sort_values(ascending=False)
plt.figure()
plt.hist(df, bin=(np.arange(0, 550, 10)))
plt.xlabel('船票价格')
plt.ylabel('频次')
plt.title('传票价格方图')
plt.show()

titanic['familysize'] = titanic.loc[:, 'SibSp'] + titanic.loc[:, 'Parch'] + 1

titanic['Sex'] = titanic['Sex'].map({'female': 0, 'male': 1}).astype(int)

from sklearn.model_selection import train_test_split
x = titanic.loc[:, ['Pclass', 'Sex', 'familysize']]
y = titanic.loc[:, ['Survived']]
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2,
                                                    random_state=42)

from sklearn import neighbors
clf = neighbors.KNeighborsClassifier(n_neighbors=20)
clf.fit(x_train, y_train)

pre = clf.predict(x_test)

from sklearn.metrics import classification_report
res = classification_report(y_test, pre)
print(res)