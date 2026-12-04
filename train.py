"""Train the Iris classifier (same model as Practical Task 6) and save it to model.joblib."""
import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from config import MODEL_PATH

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression(C=10.0, max_iter=1000)
model.fit(X_train, y_train)

print(f"Test accuracy: {accuracy_score(y_test, model.predict(X_test)):.3f}")
joblib.dump(model, MODEL_PATH)
print(f"Model saved to {MODEL_PATH.name}")
