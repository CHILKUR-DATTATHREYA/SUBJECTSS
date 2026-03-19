from flask import Flask, render_template, request
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

app = Flask(__name__)

# ---------------------------
# Generate Dataset
# ---------------------------
def generate_dataset(n=500):
    np.random.seed(42)
    data = pd.DataFrame({
        'MACHINE LEARNING': np.random.randint(35, 100, n),
        'COMPILER DESIGN': np.random.randint(35, 100, n),
        'FLAT': np.random.randint(35, 100, n),
        'CNS': np.random.randint(35, 100, n),
        'AI': np.random.randint(35, 100, n),
    })

    data['Average'] = data.mean(axis=1)

    def grade(avg):
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    data['Grade'] = data['Average'].apply(grade)
    return data


# ---------------------------
# Train Model
# ---------------------------
data = generate_dataset()
X = data[['MACHINE LEARNING','COMPILER DESIGN','FLAT','CNS','AI']]
y = data['Grade']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=200)
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))


# ---------------------------
# Routes
# ---------------------------
@app.route('/')
def home():
    return render_template('index.html', accuracy=round(accuracy*100,2))


@app.route('/predict', methods=['POST'])
def predict():
    values = [int(request.form[x]) for x in 
              ['MACHINE LEARNING','COMPILER DESIGN','FLAT','CNS','AI']]

    # server-side enforcement of 0-100 range
    for v in values:
        if v < 0 or v > 100:
            return "Scores must be between 0 and 100", 400

    prediction = model.predict([values])[0]
    avg = sum(values)/5

    return render_template('dashboard.html',
                           prediction=prediction,
                           average=round(avg,2),
                           accuracy=round(accuracy*100,2))

if __name__ == '__main__':
    app.run(debug=True)