
from flask_cors import CORS
from flask import Flask, request, jsonify, render_template
import pickle
import pandas as pd
import google.generativeai as genai

import os
from dotenv import load_dotenv

app = Flask(
    __name__,
    template_folder="html",
    static_folder=""
)

CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

gemini_model = genai.GenerativeModel(
    "gemini-2.0-flash"
)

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


    # return jsonify({
    #     "prediction": prediction
    # })


    # Gemini AI Explanation

    prompt = f"""
    A Random Forest machine learning model made a prediction.

    Customer Information:
    Age: {data['age']}
    Income: {data['income']}
    Student: {data['student']}
    Credit Rating: {data['credit_rating']}

    Prediction Result:
    {prediction}

    Provide a short and simple explanation why this customer will or will not buy a computer.
    """

    try:

        response = gemini_model.generate_content(prompt)

        explanation = response.text


    except Exception:

        explanation = f"""
        The prediction result indicates that the customer is classified as: {prediction}.

        The Random Forest model analyzed the customer's characteristics, including age group, 
        income level, student status, and credit rating, then compared these factors with 
        patterns discovered from previous customer records.

        Customer Profile Analysis:
        • Age Group: {data['age']}
        • Income Level: {data['income']}
        • Student Status: {data['student']}
        • Credit Rating: {data['credit_rating']}

        Based on the learned patterns, customers with similar profiles have shown behaviors 
        that influenced the model's decision. The combination of these attributes contributed 
        to the final prediction result.

        This prediction can support decision-making by helping identify potential customer 
        behavior, but it should be used together with business knowledge and additional 
        customer information for better accuracy.
        """


    return jsonify({
        "prediction": prediction,
        "explanation": explanation
    })

if __name__ == "__main__":
    app.run(debug=True)