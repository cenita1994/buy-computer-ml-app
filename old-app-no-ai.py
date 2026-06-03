from flask_cors import CORS
from flask import Flask, request, jsonify
import pickle
import pandas as pd


app = Flask(__name__)
CORS(app)

# Load Random Forest Model
with open("model/buy_computer_model.pkl", "rb") as file:
    model = pickle.load(file)



@app.route("/predict", methods=["POST"])
def predict():

    data = request.json


    # receive data from javascript
    age = data["age"]
    income = data["income"]
    student = data["student"]
    credit = data["credit_rating"]

    # Convert input to numbers

    age_map = {
        "<=30": 0,
        "31...40": 1,
        ">40": 2
    }

    income_map = {
        "High": 0,
        "Low": 1,
        "Medium": 2
    }

    student_map = {
        "No": 0,
        "Yes": 1
    }

    credit_map = {
        "Excellent": 0,
        "Fair": 1
    }


    age = age_map[age]
    income = income_map[income]
    student = student_map[student]
    credit = credit_map[credit]

    # create dataframe
    input_data = pd.DataFrame([[
    15,
    age,
    income,
    student,
    credit
]],
columns=[
    "Record",
    "Age",
    "Income",
    "Student",
    "Credit_Rating"
])


    # predict
    result = model.predict(input_data)


    if result[0] == 1:
        prediction = "Will Buy Computer"
    else:
        prediction = "Will Not Buy Computer"


    return jsonify({
        "prediction": prediction
    })



if __name__ == "__main__":
    app.run(debug=True)