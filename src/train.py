import argparse

from data_loader import load_data

from preprocessing import preprocess

from evaluate import evaluate_model
 
from sklearn.linear_model import LogisticRegression

from sklearn.ensemble import RandomForestClassifier

from sklearn.ensemble import GradientBoostingClassifier
 
def train(model_name="lr"):
 
    df = load_data()

    X_train, X_test, y_train, y_test = preprocess(df)
 
    if model_name == "lr":

        model = LogisticRegression(max_iter=200)

    elif model_name == "rf":

        model = RandomForestClassifier(n_estimators=200)

    elif model_name == "gb":

        model = GradientBoostingClassifier()

    else:

        raise ValueError("Unknown model")
 
    model.fit(X_train, y_train)
 
    print(f"Training complete for model: {model_name}")

    evaluate_model(model, X_test, y_test)
 
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--model", type=str, default="lr")

    args = parser.parse_args()
 
    train(args.model)

 