import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(path: str = "data.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    # Expect 'text' and 'label' columns
    return df

def train_and_evaluate(df: pd.DataFrame):
    X = df["text"]
    y = df["label"]

    # Pipeline: TF-IDF + Logistic Regression
    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("clf", LogisticRegression(max_iter=1000))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    print("Classification report:")
    print(classification_report(y_test, y_pred))

    cm = confusion_matrix(y_test, y_pred, labels=["spam", "not_spam"])
    sns.heatmap(cm, annot=True, fmt="d",
                xticklabels=["spam", "not_spam"],
                yticklabels=["spam", "not_spam"])
    plt.xlabel("Predicted")
    plt.ylabel("True")
    plt.title("Confusion Matrix for Spam Classifier")
    plt.tight_layout()
    plt.show()

    return model

if __name__ == "__main__":
    df = load_data("data.csv")
    model = train_and_evaluate(df)