from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
import numpy as np

if __name__ == '__main__':
    # Read number of features and number of training examples
    f, n = map(int, input().split())

    # Read training data
    train_data = [] 
    # f- number of features noted, f+1 - price per square foot
    for _ in range(n):
        row = list(map(float, input().split()))
        train_data.append(row)
        
    # Read number of test cases
    t = int(input())

    # Read test data
    test_data = []
    # f- number of features that we knew
    for _ in range(t):
        row = list(map(float, input().split()))
        test_data.append(row)

    # Separate features and target
    x_train = np.array([row[:f] for row in train_data])  # First f values = features
    y_train = np.array([row[f] for row in train_data])   # f-th value = target
    
    x_test = np.array(test_data)

    # Polynomial transformation
    poly_features = PolynomialFeatures(degree=2, include_bias=False)
    x_train_poly = poly_features.fit_transform(x_train)
    x_test_poly = poly_features.transform(x_test)

    # Train linear regression model
    lr_model = LinearRegression()
    lr_model.fit(x_train_poly, y_train)

    # Predict on test data
    y_pred_poly = lr_model.predict(x_test_poly)

    # Print predictions
    for y in y_pred_poly:
        print(f"{y:.2f}")
