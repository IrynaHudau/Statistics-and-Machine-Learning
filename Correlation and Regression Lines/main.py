import math
    
def findPearsonCorrelation(x,y):
    n = len(x)
    x_mean = sum(x) / n
    y_mean = sum(y) / n
    
    r_top = sum((x[i] - x_mean) * (y[i] - y_mean) for i in range(n))
    r_bott_1 = math.sqrt(sum((x[i] - x_mean) ** 2 for i in range(n)))
    r_bott_2 = math.sqrt(sum((y[i] - y_mean) ** 2 for i in range(n)))
    
    r = r_top / (r_bott_1 * r_bott_2)
    
    print(f"{r:.3f}")

def findSlopeRegressionLine(x,y):
    n = len(x)

    x_mean = sum(x) / n
    y_mean = sum(y) / n

    numerator = sum((x[i] - x_mean) * (y[i] - y_mean) for i in range(n))
    denominator = sum((x[i] - x_mean) ** 2 for i in range(n))
    m = numerator / denominator
    return m

def findProbability(y,x,x_given):
    n = len(x)

    # Means
    mean_x = sum(x) / n
    mean_y = sum(y) / n

    # Standard deviations
    std_x = math.sqrt(sum((xi - mean_x) ** 2 for xi in x) / n)
    std_y = math.sqrt(sum((yi - mean_y) ** 2 for yi in y) / n)

    numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
    r = numerator / (n * std_x * std_y)

    y_pred = mean_y + r * (std_y / std_x) * (x_given - mean_x)

    return y_pred

def findBivariantDistribution(y):
    # Regression equation of x on y: x = (107y - 20) / 9
    x_value = (107 * y - 20) / 9

    # Output the result rounded to one decimal place
    x = round(x_value, 1)

    return x

def findIntersection():
    for y in range(-100, 100):
        x1 = (5 * y - 33) / 4
        x2 = (9 * y + 107) / 20
        if x1 == x2:  
            return round(x1), round(y)
    return 0, 0
    

def findVariance(var_x):
    # Find intersection of two lines 4x-5y+33 = 0and 20x-9y-107=0
    x_intr, y_intr = findIntersection()
 
    # b_yx: regression coefficient of y on x. y = 4/5x + 33/5
    b_yx = 4/5

    # b_xy: regression coefficient of x on y. x = 9/20y + 107/20
    b_xy = 9/20

    # r: correlation coefficient
    r = math.sqrt(b_xy * b_yx)

    # Variance of y
    var_y = (b_yx / r) * var_x

    var_y = var_y ** 2

    return round(var_y, 1)

if __name__ == '__main__':
    # x = list(map(int,input().split()))
    # y = list(map(int,input().split()))
    # x = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
    # y = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

    # findPearsonCorrelation(x,y)

    # print(f"{findSlopeRegressionLine(x,y):.3f}")

    # x_given = 10
    # y_pred = findProbability(y,x,x_given)
    # print(f"{y_pred:.1f}")

    # y_bi = 7
    # x_bi = findBivariantDistribution(y_bi)
    # print(f"{x_bi:.1f}")

    x_var = 3
    y_var = findVariance(x_var)
    print(y_var)