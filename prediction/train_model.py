
import joblib
import pandas as pd

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

from customers.models import Customer


# Project paths
BASE_DIR = Path.cwd()
MODEL_DIR = BASE_DIR / "ml_models"
MODEL_DIR.mkdir(exist_ok=True)


def train_model():

    print("Loading customer data...")

    df = pd.DataFrame(list(Customer.objects.all().values()))

    # Remove unnecessary database columns
    df = df.drop(
        columns=["id", "customer_id", "created_at", "updated_at"],
        errors="ignore"
    )

    # Convert numeric columns
    numeric_columns = [
        "tenure",
        "monthly_charges",
        "total_charges"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Convert target into 0 and 1
    df["churn"] = df["churn"].astype(int)

    X = df.drop(columns=["churn"])
    y = df["churn"]

    # Identify numerical and categorical features
    numerical_features = X.select_dtypes(
        include=["number", "bool"]
    ).columns.tolist()

    categorical_features = X.select_dtypes(
        include=["object", "str"]
    ).columns.tolist()

    # Preprocessing for numerical features
    numerical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    # Preprocessing for categorical features
    categorical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    # Combine preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, numerical_features),
            ("cat", categorical_transformer, categorical_features)
        ]
    )

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            random_state=42,
            class_weight="balanced",
            n_jobs=-1
        )
    }

    results = {}

    for name, classifier in models.items():

        print(f"\nTraining {name}...")

        pipeline = Pipeline(steps=[
            ("preprocessor", preprocessor),
            ("classifier", classifier)
        ])

        pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_test)
        probabilities = pipeline.predict_proba(X_test)[:, 1]

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(y_test, predictions)
        recall = recall_score(y_test, predictions)
        f1 = f1_score(y_test, predictions)
        auc = roc_auc_score(y_test, probabilities)

        results[name] = {
            "pipeline": pipeline,
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "roc_auc": auc
        }

        print(f"\n{name} Results")
        print("Accuracy:", round(accuracy, 4))
        print("Precision:", round(precision, 4))
        print("Recall:", round(recall, 4))
        print("F1 Score:", round(f1, 4))
        print("ROC-AUC:", round(auc, 4))

        print("\nClassification Report:")
        print(classification_report(y_test, predictions))

        print("Confusion Matrix:")
        print(confusion_matrix(y_test, predictions))

    # Select the model with the highest F1 score
    best_name = max(
        results,
        key=lambda name: results[name]["f1"]
    )

    best_model = results[best_name]["pipeline"]

    model_path = MODEL_DIR / "churn_model.pkl"

    joblib.dump(best_model, model_path)

    print("\n==============================")
    print("MODEL TRAINING COMPLETED")
    print("==============================")
    print("Best model:", best_name)
    print("Saved at:", model_path)


if __name__ == "__main__":
    train_model()
