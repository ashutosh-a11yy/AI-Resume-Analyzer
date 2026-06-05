import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib
import os

class ModelTrainer:
    def __init__(self):
        self.model = GradientBoostingClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.encoder = LabelEncoder()

    def generate_synthetic_data(self, n_samples=500):
        np.random.seed(42)
        X, y = [], []
        for _ in range(n_samples):
            skills = np.random.randint(0, 20)
            exp = np.random.randint(0, 10)
            edu = np.random.randint(0, 4)
            projects = np.random.randint(0, 8)
            certs = np.random.randint(0, 5)
            achievements = np.random.randint(0, 6)
            has_email = np.random.randint(0, 2)
            has_phone = np.random.randint(0, 2)
            has_linkedin = np.random.randint(0, 2)
            has_github = np.random.randint(0, 2)
            word_count = np.random.randint(100, 1200)
            quant = np.random.randint(0, 10)

            features = [
                has_email, has_phone, has_linkedin, has_github,
                min(skills/20.0, 1.0), min(exp/10.0, 1.0), min(edu/3.0, 1.0),
                min(projects/5.0, 1.0), min(certs/5.0, 1.0), min(achievements/5.0, 1.0),
                min(word_count/1000.0, 1.0), min(quant/10.0, 1.0)
            ]

            score = (skills*2 + exp*5 + edu*5 + projects*2 + certs*3 +
                     achievements*3 + has_email*10 + has_phone*10 +
                     has_linkedin*5 + has_github*5 + quant*3)

            if score >= 70: label = 'Excellent'
            elif score >= 50: label = 'Good'
            elif score >= 30: label = 'Average'
            else: label = 'Poor'

            X.append(features)
            y.append(label)

        return np.array(X), np.array(y)

    def train(self):
        X, y = self.generate_synthetic_data()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        self.model.fit(X_train_scaled, y_train)
        y_pred = self.model.predict(X_test_scaled)
        acc = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred)
        print(f"Accuracy: {acc:.2f}")
        print(report)
        return acc, report

    def save(self):
        os.makedirs('data/models', exist_ok=True)
        joblib.dump(self.model, 'data/models/resume_classifier.joblib')
        joblib.dump(self.scaler, 'data/models/scaler.joblib')
        print("Model saved.")