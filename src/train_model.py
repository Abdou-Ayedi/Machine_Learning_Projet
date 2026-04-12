import pandas as pd
from sklearn import pipeline
from sklearn import pipeline
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report
from sklearn.model_selection import GridSearchCV
import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.decomposition import PCA




def load_data():

    X_train = pd.read_csv("../data/train_test/X_train.csv")
    X_test  = pd.read_csv("../data/train_test/X_test.csv")
    y_train = pd.read_csv("../data/train_test/y_train.csv")
    y_test  = pd.read_csv("../data/train_test/y_test.csv")

    return X_train, X_test, y_train, y_test

def train_models(X_train, y_train):

    # Flatten y
    y_train = y_train.values.ravel()

    log_model = LogisticRegression(max_iter=1000)
    dt_model = DecisionTreeClassifier()
    rf_model = RandomForestClassifier()
    knn_model = KNeighborsClassifier()
    svm_model = SVC()

    print("Training Logistic Regression...")
    log_model.fit(X_train, y_train)

    print("Training Decision Tree...")
    dt_model.fit(X_train, y_train)

    print("Training Random Forest...")
    rf_model.fit(X_train, y_train)

    print("Training KNN...")
    knn_model.fit(X_train, y_train)

    print("Training SVM...")
    svm_model.fit(X_train, y_train)

    return log_model, dt_model, rf_model , knn_model, svm_model



def evaluate_model(model, X_test, y_test):

    y_test = y_test.values.ravel()
    y_pred = model.predict(X_test)

    print(classification_report(y_test, y_pred))

def tune_decision_tree(X_train, y_train):

    y_train = y_train.values.ravel()

    numeric_features = X_train.select_dtypes(
        include=['int64','float64']
    ).columns

    categorical_features = X_train.select_dtypes(
        include=['object']
    ).columns

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ])

    # ✅ FULL PIPELINE WITH PCA
    pipe = Pipeline([
        ("preprocessing", preprocessor),
        ("pca", PCA(n_components=10)),     # 🔥 PCA HERE
        ("model", DecisionTreeClassifier())
    ])

    param_grid = {
        "model__max_depth":[3,5,10],
        "model__min_samples_split":[2,5],
        "model__min_samples_leaf":[1,5],
    }

    grid = GridSearchCV(
        pipe,
        param_grid=param_grid,
        cv=5,
        scoring="recall"
    )

    print("Tuning Decision Tree + PCA Pipeline...")
    grid.fit(X_train, y_train)

    print("Best parameters:",grid.best_params_)

    best_pipeline = grid.best_estimator_

    return best_pipeline




def main():

    X_train, X_test, y_train, y_test = load_data()
    # log_model, dt_model, rf_model , knn_model, svm_model = train_models(X_train, y_train)

    # print("Evaluating Logistic Regression...")
    # evaluate_model(log_model, X_test, y_test)

    # print("Evaluating Decision Tree...")
    # evaluate_model(dt_model, X_test, y_test)

    # print("Evaluating Random Forest...")
    # evaluate_model(rf_model, X_test, y_test)

    # print("Evaluating KNN...")
    # evaluate_model(knn_model, X_test, y_test)

    # print("Evaluating SVM...")
    # evaluate_model(svm_model, X_test, y_test)

    # we choose Decision Tree based on the evaluation results

    print("\nApplying GridSearchCV on Decision Tree...")

    
    best_pipeline = tune_decision_tree(X_train, y_train)

    print("\nTuned Pipeline Performance")
    evaluate_model(best_pipeline,X_test,y_test)

    joblib.dump(best_pipeline,"../models/churn_pipeline_1.pkl")

    print("✅ Pipeline saved successfully")











if __name__ == "__main__":
    main()
    # we will choose Decision Tree