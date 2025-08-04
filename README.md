# Disease_prediction-using-django-and-machine_learning.


Disease Prediction Web Application

A Django-based web application that uses machine learning to predict diseases based on symptoms.
Features

    User-friendly interface for symptom selection
    Machine learning model for disease prediction
    Responsive design for desktop and mobile devices
    Search functionality for easy symptom finding
    Confidence score for prediction results

Technical Stack

    Backend: Django 5.2.2
    Machine Learning: scikit-learn, pandas, numpy
    Frontend: HTML, CSS, JavaScript, Bootstrap 5
    Database: SQLite (default Django database)

Project Structure

disease_prediction_app/
├── disease_prediction/       # Django project settings
├── predictor/               # Django app for disease prediction
│   ├── model/               # Machine learning model files
│   ├── templates/           # HTML templates
│   ├── forms.py            # Form definitions
│   ├── ml_model.py         # Machine learning model class
│   ├── models.py           # Database models
│   ├── urls.py             # URL routing
│   └── views.py            # View functions
├── media/                  # Media files (datasets, uploads)
├── static/                 # Static files (CSS, JS, images)
├── templates/              # Global templates
├── venv/                   # Virtual environment
├── manage.py               # Django management script
└── README.md               # This file

Installation

    Clone the repository:

    git clone <repository-url>
    cd disease_prediction_app

    Create and activate a virtual environment:

    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

    Install dependencies:

    pip install -r requirements.txt

    Apply migrations:

    python manage.py migrate

    Run the development server:

    python manage.py runserver

    Access the application at http://localhost:8000

Usage

    Navigate to the home page
    Click on "Get Started" or "Predict" in the navigation bar
    Select all symptoms that apply to you
    Click "Get Prediction" to see the results
    View the predicted disease and confidence score

Model Training

The machine learning model is trained on a dataset of disease symptoms. To retrain the model with a new dataset:

    Place your dataset in the media/datasets/ directory
    Run the training script:

    python train_model.py

Deployment

For production deployment:

    Update settings.py with production settings:
        Set DEBUG = False
        Update ALLOWED_HOSTS
        Configure a production database

    Collect static files:

    python manage.py collectstatic

    Use a production WSGI server like Gunicorn:

    gunicorn disease_prediction.wsgi:application

    Set up a reverse proxy with Nginx or Apache

License

This project is licensed under the MIT License - see the LICENSE file for details.
Acknowledgements

    Dataset provided by the user
    Built with Django and scikit-learn

