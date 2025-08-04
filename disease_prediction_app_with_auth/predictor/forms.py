from django import forms
import pickle
import os

class PredictionForm(forms.Form):
    """
    Form for disease prediction input based on symptoms
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Load the list of symptoms from the pickle file
        try:
            with open('predictor/model/symptoms.pkl', 'rb') as f:
                symptoms = pickle.load(f)
                
            # Create a checkbox field for each symptom
            for symptom in symptoms:
                # Clean up symptom name for display
                display_name = symptom.strip()
                if display_name.startswith(' '):
                    display_name = display_name[1:]
                display_name = display_name.replace('_', ' ').title()
                
                # Create the field
                self.fields[symptom] = forms.BooleanField(
                    label=display_name,
                    required=False,
                    widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
                )
        except (FileNotFoundError, pickle.UnpicklingError):
            # If the file doesn't exist or can't be loaded, add a message field
            self.fields['message'] = forms.CharField(
                widget=forms.HiddenInput(),
                initial="Model not trained yet. Please train the model first.",
                required=False
            )
