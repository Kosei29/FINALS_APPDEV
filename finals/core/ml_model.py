# core/ml_model.py

from sklearn.tree import DecisionTreeClassifier
from .models import Student
import csv

model = None  # This will store our trained model

def convert_data():
    X, y = [], []
    gender_map = {'M': 0, 'F': 1}

    # Load from existing students in the database
    for student in Student.objects.exclude(course=''):
        X.append([
            student.age,
            gender_map.get(student.gender.upper(), 0),
            hash(student.interest.lower()) % 1000
        ])
        y.append(student.course)

    # Load from pretraining CSV (if exists)
    try:
        with open('core/pretrain_data.csv', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                X.append([
                    int(row['age']),
                    gender_map.get(row['gender'].upper(), 0),
                    hash(row['interest'].lower()) % 1000
                ])
                y.append(row['course'])
    except FileNotFoundError:
        pass

    return X, y

def train_model():
    global model
    X, y = convert_data()
    if len(X) > 0:
        model = DecisionTreeClassifier()
        model.fit(X, y)

def predict_course(age, gender, interest):
    if model is None:
        train_model()  # Train if not trained yet
    if model:
        gender_num = 0 if gender.upper() == 'M' else 1
        interest_num = hash(interest.lower()) % 1000
        return model.predict([[age, gender_num, interest_num]])[0]
    return "Unknown"