# Disease Prediction Web Application

A Django-based web application that uses machine learning to predict diseases based on symptoms.

## Features

- User-friendly interface for symptom selection
- Machine learning model for disease prediction
- Responsive design for desktop and mobile devices
- Search functionality for easy symptom finding
- Confidence score for prediction results

## Technical Stack

- **Backend**: Django 5.2.2
- **Machine Learning**: scikit-learn, pandas, numpy
- **Frontend**: HTML, CSS, JavaScript, Bootstrap 5
- **Database**: SQLite (default Django database)

## Project Structure

```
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
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd disease_prediction_app
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```
   python manage.py migrate
   ```

5. Run the development server:
   ```
   python manage.py runserver
   ```

6. Access the application at http://localhost:8000

## Usage

1. Navigate to the home page
2. Click on "Get Started" or "Predict" in the navigation bar
3. Select all symptoms that apply to you
4. Click "Get Prediction" to see the results
5. View the predicted disease and confidence score

## Model Training

The machine learning model is trained on a dataset of disease symptoms. To retrain the model with a new dataset:

1. Place your dataset in the `media/datasets/` directory
2. Run the training script:
   ```
   python train_model.py
   ```

## Deployment

For production deployment:

1. Update `settings.py` with production settings:
   - Set `DEBUG = False`
   - Update `ALLOWED_HOSTS`
   - Configure a production database

2. Collect static files:
   ```
   python manage.py collectstatic
   ```

3. Use a production WSGI server like Gunicorn:
   ```
   gunicorn disease_prediction.wsgi:application
   ```

4. Set up a reverse proxy with Nginx or Apache

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgements

- Dataset provided by the user
- Built with Django and scikit-learn
