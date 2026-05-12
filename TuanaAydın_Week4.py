"""
Assignment: Logistic Regression Classifier
Author: [Tuana Aydın]
Date: [27.10.2025 Monday]

Description:
    A basic Logistic Regression classifier for the Iris dataset.
    Follow OOP principles and fill in all TODO sections.
"""

# ===== IMPORTS =====
import numpy as np
import pandas as pd
import sklearn.model_selection
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

##numpy and pandas isn't used.However,I left them cause these were in the original .py file.

# ===== CLASS DEFINITION =====
class IrisLogisticRegression:
    """A simple Logistic Regression pipeline for the Iris dataset."""

    def __init__(self):
        """Initialize model and dataset variables."""
        self.model = None
        self.X_train, self.X_test = None, None
        self.y_train, self.y_test = None, None

    def load_data(self):
        """Load and split the Iris dataset."""
        # TODO: Load data and split into train/test sets (test_size=0.3, random_state=42)
        iris = load_iris()  # Uploading the data from sklearn
        X = iris.data
        y = iris.target
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y,test_size=0.3,random_state=42  # The task given in TODO is implemented.
        )

        # train_test_split is used in the load_data function.


    def build_model(self):
        """Initialize the Logistic Regression model."""
        # TODO: Create a LogisticRegression model (max_iter=200)
        self.model = LogisticRegression(max_iter=200)  # The task given in TODO is implemented.

    def train(self):
        """Train the Logistic Regression model."""
        # TODO: Fit model on the training data
        self.model.fit(self.X_train, self.y_train)

    def evaluate(self):
        """Evaluate the model using accuracy and classification report."""
        # TODO: Predict on test data and print accuracy and report
        y_pred = self.model.predict(self.X_test)
        acc = accuracy_score(self.y_test, y_pred)
        print(f"Model Accuracy: {acc:.2f}")
        print("\nClassification Report:\n", classification_report(self.y_test, y_pred,))

    def run(self):
        """Execute the full classification pipeline."""
        self.load_data()
        self.build_model()
        self.train()
        self.evaluate()


# ===== MAIN EXECUTION =====
if __name__ == "__main__":
    pipeline = IrisLogisticRegression()
    pipeline.run()
