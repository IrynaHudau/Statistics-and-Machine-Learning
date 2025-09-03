from sklearn.feature_selection import RFE
from sklearn.linear_model import LinearRegression
import pandas as pd

def selectFeatures(data):
    # Select data from the first test case
    scores = data['test_scores']
    gpa = data['averg_gpa']
    scores_transposed = list(zip(*scores))

    X = pd.DataFrame(scores_transposed, columns=[i+1 for i in range(5)])
    y = pd.Series(gpa)

    model = LinearRegression()

    # Applying RFE
    rfe = RFE(estimator=model, n_features_to_select=1)  # Change n_features_to_select as needed
    rfe.fit(X, y)

    # Create feature ranking DataFrame
    feature_ranking = pd.DataFrame({
        'Feature': X.columns,
        'Ranking': rfe.ranking_
    })

    top_features = feature_ranking[feature_ranking['Ranking'] == 1]
    first_top_feature = top_features.iloc[0]
    print(first_top_feature['Feature'])


if __name__ == '__main__':
    T = int(input())
    test_data = []
    for _ in range(T):
        student_num = int(input())
        averg_gpa = list(map(float, input().split()))
        test_scores = []
        for _ in range(5):
            scores = list(map(float, input().split()))
            test_scores.append(scores)
 
        test_data.append({'averg_gpa': averg_gpa, 'test_scores': test_scores})

    for num_T in range(T):
        selectFeatures(test_data[num_T])
    
