from django.db import models

class PredictionResult(models.Model):
    """
    Model to store prediction results
    Will be customized based on the dataset provided by the user
    """
    prediction_date = models.DateTimeField(auto_now_add=True)
    result = models.CharField(max_length=100)
    confidence = models.FloatField(default=0.0)
    
    # Additional fields will be added based on the dataset structure
    
    def __str__(self):
        return f"Prediction {self.id}: {self.result} ({self.confidence:.2f})"
