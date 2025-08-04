from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    date_of_birth = models.DateField(null=True, blank=True)
    phone_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    
    # Medical history fields
    allergies = models.TextField(blank=True, help_text="List any known allergies")
    medications = models.TextField(blank=True, help_text="Current medications")
    chronic_conditions = models.TextField(blank=True, help_text="Chronic medical conditions")
    family_history = models.TextField(blank=True, help_text="Relevant family medical history")
    emergency_contact = models.CharField(max_length=200, blank=True, help_text="Emergency contact name and phone")
    
    def __str__(self):
        return f"{self.user.username}'s Profile"

class PredictionHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    symptoms = models.JSONField()
    predicted_disease = models.CharField(max_length=100)
    confidence = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.predicted_disease} ({self.created_at.strftime('%Y-%m-%d')})"
