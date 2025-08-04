from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .ml_model import DiseasePredictor
from .forms import PredictionForm
from accounts.models import PredictionHistory
import os
import pickle
import numpy as np
import json

def index(request):
    """
    Home page view
    """
    return render(request, 'predictor/index.html')

@login_required
def predict(request):
    """
    View to handle prediction requests
    """
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            # Get form data
            input_data = form.cleaned_data
            
            # Make prediction
            try:
                # Load the model and related files
                with open('predictor/model/disease_model.pkl', 'rb') as f:
                    model = pickle.load(f)
                with open('predictor/model/label_encoder.pkl', 'rb') as f:
                    label_encoder = pickle.load(f)
                with open('predictor/model/feature_names.pkl', 'rb') as f:
                    feature_names = pickle.load(f)
                
                # Prepare input features
                features = np.zeros(len(feature_names))
                for i, feature in enumerate(feature_names):
                    if feature in input_data and input_data[feature]:
                        features[i] = 1
                
                # Make prediction
                prediction_idx = model.predict([features])[0]
                disease = label_encoder.inverse_transform([prediction_idx])[0]
                
                # Get probability
                probabilities = model.predict_proba([features])[0]
                confidence = probabilities[prediction_idx] * 100
                
                # Get selected symptoms for display
                selected_symptoms = [feature.replace('_', ' ').strip().title() 
                                    for feature in feature_names 
                                    if feature in input_data and input_data[feature]]
                
                # Save prediction to user history
                if request.user.is_authenticated:
                    PredictionHistory.objects.create(
                        user=request.user,
                        symptoms=selected_symptoms,
                        predicted_disease=disease,
                        confidence=confidence
                    )
                
                # Render result
                return render(request, 'predictor/result.html', {
                    'result': {
                        'disease': disease,
                        'confidence': confidence,
                        'selected_symptoms': selected_symptoms
                    }
                })
            except Exception as e:
                # If there's an error, return to the form with an error message
                form.add_error(None, f"Prediction error: {str(e)}")
    else:
        form = PredictionForm()
    
    return render(request, 'predictor/predict.html', {'form': form})

def about(request):
    """
    About page view
    """
    return render(request, 'predictor/about.html')

@login_required
def train_model(request):
    """
    View to handle model training
    For admin use only
    """
    if request.method == 'POST' and request.FILES.get('dataset'):
        # Save uploaded file
        dataset = request.FILES['dataset']
        file_path = os.path.join('media', 'datasets', dataset.name)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'wb+') as destination:
            for chunk in dataset.chunks():
                destination.write(chunk)
        
        # Train model
        predictor = DiseasePredictor()
        result = predictor.train_model(file_path)
        
        return JsonResponse(result)
    
    return render(request, 'predictor/train.html')
