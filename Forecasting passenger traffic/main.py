from sklearn.svm import SVC

if __name__ == '__main__':
    N = int(input())
    data_train = []
    labels = []
    for _ in range(N):
        row = input().split()
        month_num = int(row[0].split('_')[1]) 
        passen_num = int(row[1])
        data_train.append([month_num])
        labels.append(passen_num)

    model = SVC(kernel='rbf', probability=True)
    model.fit(data_train, labels)

    data_test = [[i] for i in range(1, 13)] 
    y_pred =  model.predict(data_test)

    for pred in y_pred:
        print(pred)