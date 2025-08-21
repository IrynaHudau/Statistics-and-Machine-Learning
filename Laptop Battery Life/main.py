import math
import os
import random
import re
import sys
import numpy as np
from sklearn.linear_model import LinearRegression

def read_file(file_name = 'trainingdata.txt'):
    data = []
    with open(file_name, "r") as file:
        for line in file:
            try:
                x, y = map(float, line.strip().split(","))
                data.append((x,y))
            except:
                continue
    return data
    
def linear_regression(data):
    n = len(data)
    m_x = np.mean([x for x,y in data]) 
    m_y = np.mean([y for x,y in data])
    
    sum_xy = sum(x * y for x, y in data)
    sum_x_squared = sum(x * x for x, y in data)
    
    SS_xy = sum_xy - n * m_y * m_x
    SS_xx = sum_x_squared - n * m_x * m_x
    
    if SS_xx == 0:
        return 0, 0 
    
    m = SS_xy / SS_xx
    b = m_y - m * m_x
    
    return m,b

if __name__ == '__main__':
    timeCharged = float(input().strip())
    
    file_data = read_file()
    # battery_life ≈ 2 × charge_time
    linear_data = [point for point in file_data if point[1] < 8.0]

    m,b = linear_regression(linear_data)
    y = m * timeCharged + b
    
    X = np.array([x for x,y in linear_data]).reshape(-1, 1) 
    Y = np.array([y for _, y in linear_data])

    lin_reg_model = LinearRegression()
    lin_reg_model.fit(X, Y)
    y_pred = lin_reg_model.predict(np.array([[timeCharged]]))


    print(f"{min(y,8.00):.2f}") 
    print(f"{min(y_pred[0], 8.00):.2f}")

