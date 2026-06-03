function predict(){

    let resultText = document.getElementById("result");

    resultText.innerHTML = "Predicting...";


    let data = {

        age: document.getElementById("age").value,
        income: document.getElementById("income").value,
        student: document.getElementById("student").value,
        credit_rating: document.getElementById("credit").value

    };


    fetch("http://127.0.0.1:5000/predict", {

        method: "POST",

        headers:{
            "Content-Type":"application/json"
        },

        body: JSON.stringify(data)

    })

    .then(response => response.json())

    .then(result => {


        resultText.innerHTML = 
        `
        Prediction Complete <br><br>

        Result: ${result.prediction}
        `;

    });

}