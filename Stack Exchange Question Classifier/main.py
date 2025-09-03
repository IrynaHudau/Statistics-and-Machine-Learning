import json
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Read training data
def fileRead(filename):
    train_data = []
    labels = []
    with open(filename, 'r') as file:
        for line in file:
            try:
                item = json.loads(line.strip())
                if isinstance(item, dict) and 'question' in item and 'excerpt' in item and 'topic' in item:
                    row = f"{item['question']} {item['excerpt']}"
                    label = item['topic']
                    train_data.append(row)
                    labels.append(label)
                else:
                    print("Skipping line (not a valid JSON object):", item)
            except json.JSONDecodeError:
                print("Skipping line (invalid JSON):", line.strip())
    return train_data, labels


if __name__ == '__main__':
    train_data, labels = fileRead("training.json")

    vectorizer = CountVectorizer()
    X_train = vectorizer.fit_transform(train_data)

    model = MultinomialNB()
    model.fit(X_train, labels)        


    N = int(input())
    data_test = []
    for _ in range(N):
        json_obj = input()
        parsed = json.loads(json_obj) 
        row = f"{parsed['question']} {parsed['excerpt']}"
        data_test.append(row)

    X_test = vectorizer.transform(data_test)

    y_pred =  model.predict(X_test)

    for pred in y_pred:
        print(pred)