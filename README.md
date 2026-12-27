# Stress Prediction Web Application

## Project Overview
The Stress Prediction Web Application is a machine learning-based web application designed to estimate stress levels using user-provided lifestyle and daily routine information.

The application provides an interactive dashboard where users can enter their routine details, view predicted stress levels, understand contributing factors, and receive suggested next steps.

## Key Features
- User registration and login
- Interactive stress prediction dashboard
- Daily routine and lifestyle input form
- Machine learning-based stress prediction
- Prediction confidence visualization
- Routine breakdown and comparison with target habits
- Recent prediction history
- Personalized suggested next steps

## Technologies Used
- **Python** – Backend and prediction logic
- **Django** – Web application framework
- **HTML** – Web page structure
- **CSS** – User interface styling
- **SQLite** – Local database
- **Machine Learning** – Stress level prediction
- **Git and GitHub** – Version control

## Project Structure
```text
stress-prediction-project/
├── manage.py
├── check_db.py
├── stress_project/
│   ├── app.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   ├── static/
│   │   └── style.css
│   └── templates/
│       ├── login.html
│       ├── register.html
│       └── predictor.html
└── .gitignore
```

## How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/varenyamankala/stress-prediction-project.git
cd stress-prediction-project
```

### 2. Create a virtual environment
```bash
python -m venv venv
```

Activate it on Windows:
```cmd
venv\Scripts\activate
```

### 3. Install dependencies
Install the Python packages required by the application.

### 4. Configure the secret key
Set the DJANGO_SECRET_KEY environment variable to a randomly generated secret key before starting the application.

### 5. Start the application
Run the project using its entry point and open the local URL displayed in the terminal.

## Project Purpose
This project demonstrates the integration of machine learning, Python backend development, database management, and web technologies in a practical application.

## Future Improvements
- Improve prediction accuracy using additional training data
- Add more detailed visual analytics
- Improve model evaluation and explainability
- Deploy the application online

## Disclaimer
This application is an educational project. Its predictions are not medical diagnoses or substitutes for professional mental health advice.
