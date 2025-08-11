from sklearn.datasets import load_iris
iris = load_iris()
data = iris['data']
label = iris['target']

print(len(set(label)))

import matplotlib.pyplot as plt
plt.scatter(data[:, 0], data[:, 1])
plt.show()

from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(data, label, test_size=0.2)

from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler().fit(x_train)
scaler_x_train = scaler.transform(x_train)
scaler_x_test = scaler.transform(x_test)

from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier()
model.fit(scaler_x_train, y_train)

from sklearn.metrics import classification_report
pre = model.predict(scaler_x_test)
res = classification_report(y_test, pre)
print(res)
