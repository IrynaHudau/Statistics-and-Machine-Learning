import os
import json

FILENAME = 'data.json'

def read_json_file(filepath):
    # If file does not exist, create it with empty list
    if not os.path.exists(filepath):
        with open(filepath, 'w') as f:
            json.dump({"money": 0, "stocks": []}, f)
        return {"money": 0, "stocks": []}
    
    with open(filepath, 'r') as f:
        return json.load(f)

def write_json_file(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

def loadInitDataFile(m, init_data, filepath = FILENAME):
    file_data = read_json_file(filepath)
    existing_data = file_data.get("stocks", [])

    if not existing_data:
        file_data["stocks"] = init_data
        file_data["money"] = m 
        write_json_file(filepath, file_data)
    else:
        for new_stock in init_data:
            for old_stock in existing_data:
                if old_stock['name'] == new_stock['name']:
                    latest_price = float(new_stock['prices'][-1])
                    old_stock['prices'].append(latest_price)
                    # old_stock['owned'] = new_stock['owned']
                    break
        write_json_file(filepath, file_data)

def update_stock_ownership(filepath, stock_name, amount, mode):
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"Error: '{filepath}' not found or is malformed.")
        return
    
    updated = False
    stocks = data.get("stocks", [])
    for item in stocks:
        if item['name'] == stock_name:
            if mode == 'BUY':
                item['owned'] = int(item.get('owned', 0)) + int(amount)
            elif mode == 'SELL':
                item['owned'] = max(0, int(item.get('owned', 0)) - int(amount))
            updated = True
            break

    if updated:
        data["stocks"] = stocks
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)


def converToArrays(data):
    stock_names = []
    owned = []
    prices = []

    for item in data:
        stock_names.append(item['name'])
        owned.append(item['owned'])
        prices.append(item['prices'])

    return stock_names, owned, prices


def trend_score(prices):
    diffs = [prices[i+1] - prices[i] for i in range(len(prices) - 1)]
    return sum(diffs)


def stock_prediction(stock_names, owned, prices):
    stock_forecast = []
    n = len(stock_names)
    for i in range(n):
        stock_name = stock_names[i]
        stock_owned = int(owned[i])
        stock_prices = [float(price) for price in prices[i]]

        trend = trend_score(stock_prices)
        max_price = max(stock_prices)
        min_price = min(stock_prices)
        curr_price = stock_prices[-1]

        stock_forecast.append({
            'name': stock_name,
            'owned': stock_owned,
            'trend': trend,
            'curr_price': curr_price,
            'max_price': max_price,
            'min_price': min_price
        })

    return stock_forecast

def printTransactions(m, k, d, stock_names, owned, prices):
    stock_transactions = []
    money_earned_today = 0

    if d == 1:
        for i in range(k):
            revenue_money = 0
            if owned[i] > 0:
                stock_name = stock_names[i]
                stock_owned = int(owned[i])
                stock_prices = float(prices[i][-1])

                revenue_money =  stock_prices * stock_owned
                stock_transactions.append([stock_name, 'SELL', stock_owned])

            money_earned_today += revenue_money
        
    else:
        predicted_data = stock_prediction(stock_names, owned, prices)

        left_money = m
        revenue_money = 0

        for stock in predicted_data:
            name = stock['name']
            owned = stock['owned']
            trend = stock['trend']
            curr_price = stock['curr_price']

            # BUY: if trend is negative (price dropping)
            if trend < 0 and left_money >= curr_price:
                num_to_buy = int(left_money // curr_price)
                if num_to_buy > 0:
                    left_money -= round(num_to_buy * curr_price, 2)
                    update_stock_ownership(FILENAME, name, num_to_buy, 'BUY')
                    stock_transactions.append([name, 'BUY', num_to_buy])

            # SELL: if trend is positive (price rising)
            elif trend > 0 and owned > 0:
                num_to_sell = owned 
                revenue_money += round(num_to_sell * curr_price, 2)
                update_stock_ownership(FILENAME, name, num_to_sell, 'SELL')
                stock_transactions.append([name, 'SELL', num_to_sell])

        money_earned_today = round(left_money + revenue_money, 2)
        # Save updated money
        file_data = read_json_file(FILENAME)
        file_data["money"] = round(money_earned_today, 2)
        write_json_file(FILENAME, file_data)

        # Re-read file to update in-memory data after changes
        data = read_json_file(FILENAME)
        stock_names, owned, prices = converToArrays(data["stocks"])
    
    print(len(stock_transactions))
    for transaction in stock_transactions:
        print(transaction[0], transaction[1], transaction[2])


if __name__ == '__main__':
    m, k, d = input().split()
    m = round(float(m), 2)
    k = int(k)
    d = int(d)

    init_data = []

    for _ in range(k):
        row = input().split()
        name = row[0]
        owned = int(row[1])
        prices = [float(price) for price in row[2:]]
        init_data.append({'name': name, 'owned': owned, 'prices': prices})

    loadInitDataFile(m,init_data)
    data = read_json_file(FILENAME)
    stock_names, owned, prices = converToArrays(data["stocks"])
    m = data.get("money", m)

    printTransactions(m, k, d, stock_names, owned, prices)
    

