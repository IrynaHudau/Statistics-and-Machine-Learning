import math


# Constant for computing the confidence interval.
T = 1.96  

# 1. Find Mean of this array
def findMean(n, data):
    return sum(data)/n

# 2. Find Median of this array
def findMedian(n, data):
    sorted_data = sorted(data)
    mid_data = n // 2
    if n % 2 == 0:
        average = (sorted_data[mid_data-1] + sorted_data[mid_data]) /  2
        return average
    else:
        return sorted_data[mid_data]
    
def get_key_of_max_value(data_dict):
    if not data_dict:
        return None  

    max_val = max(data_dict.values())

    keys_with_max_val = [key for key, val in data_dict.items() if val == max_val]

    return min(keys_with_max_val)
    
# 3. Find Mode of this array
def findMode(data):
    data_dict = {}

    for num in data:
        if num in data_dict:
            data_dict[num] += 1
        else:
            data_dict[num] = 1
    
    return get_key_of_max_value(data_dict)

# 4. Find Standard Deviation of this array
def findSD(n, data, m):
    sd = (sum(map( lambda x: (x - m) ** 2, data)) / n) ** 0.5
    return sd

# 5. Lower and Upper Boundary of the 95% Confidence Interval for the mean, Traditional way
def findLowUpperBoundary(n, mean, sd):
    standart_err = sd /  math.sqrt(n)
    margin_of_error = T * standart_err
    low_bound =  mean - margin_of_error
    upp_bound =  mean + margin_of_error

    return low_bound, upp_bound


if __name__ == '__main__':
    n = int(input())
    data = list(map(int, input().split()))
    print(data)

    mean = findMean(n, data)
    print(f"Mean: {mean:.1f}")

    median = findMedian(n, data)
    print(f"Median: {median:.1f}")

    mode = findMode(data)
    print(f"Median: {mode:.1f}")

    ds = findSD(n, data, mean)
    print(f"Standart Diviation: {ds:.1f}")

    low, upp = findLowUpperBoundary(n , mean, ds)
    print(f"Lower and Upper Boundary of Confidence Interval: {low:.1f}   {upp:.1f}")