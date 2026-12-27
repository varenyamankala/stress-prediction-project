# Stress Prediction Web Application

A Flask web application that estimates stress level (Low, Moderate, or High) from daily lifestyle inputs such as sleep, work/study, exercise, screen time, and social time.

The prediction is made with a scikit-learn Logistic Regression model, and the app shows the predicted level, the model's confidence, simple recommendations, and the signed-in user's recent prediction history.

> This is an educational project. Its predictions are not medical diagnoses and are not a substitute for professional mental-health advice.

## Features

- User registration and login with hashed passwords (Werkzeug) and Flask sessions
- Protected prediction page, accessible only after login
- Five lifestyle inputs (sleep, work/study, exercise, screen, and social hours), validated on the server
- Stress-level prediction with model confidence percentage
- Simple recommendations based on the predicted level
- Prediction history saved per user in SQLite

## Technologies Used

- **Python** – backend and prediction logic
- **Flask** – web framework, routing, sessions, and Jinja templates
- **scikit-learn** – Logistic Regression model
- **NumPy / pandas** – data handling for model input
- **SQLite** – local database for users and predictions
- **HTML / CSS / JavaScript** – user interface and form submission
- **Git and GitHub** – version control

## How the Model Works

The app trains a Logistic Regression classifier at start-up on a small built-in sample dataset that maps lifestyle-hour patterns to Low, Moderate, and High stress labels. It then uses the trained model to predict a level for the user's inputs and reports the model's confidence for that prediction.

This sample dataset is for demonstration and learning purposes. A future improvement is to train and evaluate the model on a larger, sourced dataset with a proper train/test split and accuracy metrics.

## Project Structure

```text
stress-prediction-project/
├── requirements.txt
├── check_db.py
└── stress_project/
    ├── app.py
    ├── static/
    │   └── style.css
    └── templates/
        ├── login.html
        ├── register.html
        └── predictor.html
```

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/varenyamankala/stress-prediction-project.git
cd stress-prediction-project
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

On Windows (PowerShell):

```powershell
venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set the Flask secret key

Generate a secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Then set it as an environment variable. On Windows (PowerShell):

```powershell
$env:FLASK_SECRET_KEY = "paste-your-generated-key-here"
```

On macOS/Linux:

```bash
export FLASK_SECRET_KEY="paste-your-generated-key-here"
```

Never commit a real secret key to GitHub.

### 5. Start the application

```bash
python stress_project/app.py
```

Then open the local URL shown in the terminal (by default, `http://127.0.0.1:5000`).

## Future Improvements

- Train and evaluate the model on a larger, sourced dataset
- Add model evaluation metrics and explainability for predictions
- Add richer visual analytics for routine patterns
- Deploy the application online

## Disclaimer

This application is an educational project. Its predictions are not medical diagnoses or substitutes for professional mental-health advice.
