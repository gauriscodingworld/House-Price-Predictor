# 🏠 House Price Prediction System (India)

> *"The data isn’t perfect — but the prediction logic still tells a meaningful story."*

This is a **machine learning–based house price prediction project** built using **Python and Scikit-learn**. The model predicts house prices based on a few practical parameters such as **location (state), number of rooms, square footage, and family type**.

This project is designed as a **learning-focused mini project**, where the emphasis is on **understanding the ML pipeline**, not claiming unrealistic accuracy.

---

## 📌 Project Objective

* To understand the **end-to-end workflow** of a machine learning project
* To apply **Linear Regression** on real-style housing data
* To analyze how **parameters affect house prices**
* To show that even with **imperfect data**, a model can still work reasonably well

---

## ⚠️ Dataset Disclaimer (Important & Honest)

The dataset used in this project is **not highly accurate or industry-grade**.

* The data is **limited in size**
* Some values are **synthetic / approximated**
* Real-world factors like market trends, amenities, exact locality, inflation, etc. are **not included**

🔍 **Why use it then?**

Because the goal of this project is to:

* Learn **how ML models behave**
* Understand **feature impact on predictions**
* Practice **data preprocessing, training, testing, and evaluation**

👉 Even with these limitations, the **project works well as a proof of concept** and produces **logical, consistent predictions**.

> *"Accuracy is limited by data — not by understanding."*

---

## 🧠 Parameters Used for Prediction

The model predicts house prices using the following parameters:

| Parameter    | Description                                 | Why It Matters                  |
| ------------ | ------------------------------------------- | ------------------------------- |
| `State`      | Indian state (e.g., Maharashtra, Karnataka) | Location strongly affects price |
| `Rooms`      | Number of rooms                             | More rooms → higher price       |
| `SquareFeet` | Total area of the house                     | Larger area → higher value      |
| `FamilyType` | Joint / Nuclear family                      | Influences house size & type    |

Categorical parameters are converted using **One-Hot Encoding** so that the ML model can understand them.

---

## ⚙️ Machine Learning Workflow

1. 📥 Load dataset (`house_prices_india.csv`)
2. 🔍 Explore and understand the data
3. 🔄 Preprocess data (One-Hot Encoding)
4. ✂️ Split data into **training (80%)** and **testing (20%)**
5. 📈 Train a **Linear Regression model**
6. 📊 Evaluate model using:

   * Mean Squared Error (MSE)
   * R² Score
7. 👤 Predict house price based on **user input**

---

## 📊 Model Evaluation

The model is evaluated using:

* **Mean Squared Error (MSE)** – Shows average prediction error
* **R² Score** – Indicates how well the model explains price variation

⚠️ Due to dataset limitations:

* R² score may not be very high
* Predictions should be seen as **approximate**, not exact market prices

Still, the predictions follow **logical trends**, which proves the model is working correctly.

---

## 🚀 Features

✔ Simple and beginner-friendly ML model
✔ Clear parameter-based predictions
✔ User input support from terminal
✔ Visual comparison of actual vs predicted prices
✔ Honest handling of imperfect data

---

## 🛠️ Tech Stack

* **Language:** Python 3
* **Libraries:**

  * Pandas
  * NumPy
  * Matplotlib
  * Scikit-learn

---

## 📂 Project Structure

```
├── house_price_prediction.py
├── house_prices_india.csv
├── README.md
```

---

## ▶️ How to Run

1. Install required libraries

   ```bash
   pip install pandas numpy matplotlib scikit-learn
   ```

2. Make sure the dataset file exists

   ```
   house_prices_india.csv
   ```

3. Run the program

   ```bash
   python house_price_prediction.py
   ```

4. Enter details when prompted to get predicted price

---

## 🎓 Learning Outcomes

By completing this project, you understand:

* How Linear Regression works
* Why dataset quality affects accuracy
* How to preprocess categorical data
* How to evaluate ML models properly
* Why **working logic > fake accuracy**

---

## 🌟 Why This Project Is Still Valuable

Even though the dataset is not perfect, this project:

* Demonstrates **clear ML thinking**
* Shows **correct use of algorithms**
* Is ideal for **college labs & viva**
* Looks honest and mature on a resume

> *"A simple model with clear logic beats a complex model with no understanding."*

---

## 👨‍💻 Author

**Gauri Ranjan Gujar**
Computer Engineering Student
Interested in **AI/ML, Data Science & Cybersecurity**

---

> *"Not perfect data. Not perfect predictions. Perfect learning."*
