function predict() {
  let resultText = document.getElementById("result");

  resultText.innerHTML = "Analyzing customer data...";

  let data = {
    age: document.getElementById("age").value,

    income: document.getElementById("income").value,

    student: document.getElementById("student").value,

    credit_rating: document.getElementById("credit").value,
  };

  fetch("http://127.0.0.1:5000/predict", {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify(data),
  })
    .then((response) => response.json())

    .then((result) => {
      resultText.innerHTML = `

        <div class="result">

        <h3>Prediction Result</h3>


        <h2>${result.prediction}</h2>


        <h3>AI Interpretation</h3>


        <p>

        ${result.explanation}

        </p>


        </div>

        `;
    })

    .catch((error) => {
      resultText.innerHTML = "Unable to connect to prediction server.";
    });
}
