from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.http import HttpResponse, JsonResponse
from django.db.models import Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
import json
import csv
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from .forms import SignUpForm, UserLoginForm, UserUpdateForm, ProfileUpdateForm
from .models import PredictionHistory

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            messages.success(request, f'Account created for {username}! You are now logged in.')
            return redirect('index')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                next_url = request.GET.get('next', 'index')
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('index')

@login_required
def profile_view(request):
    prediction_history = PredictionHistory.objects.filter(user=request.user)
    
    # Handle medical history form submission
    if request.method == 'POST':
        if request.POST.get('form_type') == 'medical_history':
            profile = request.user.profile
            profile.allergies = request.POST.get('allergies', '')
            profile.medications = request.POST.get('medications', '')
            profile.chronic_conditions = request.POST.get('chronic_conditions', '')
            profile.family_history = request.POST.get('family_history', '')
            profile.emergency_contact = request.POST.get('emergency_contact', '')
            profile.save()
            messages.success(request, 'Medical history updated successfully!')
            return redirect('profile')
        else:
            # Handle profile update form
            user_form = UserUpdateForm(request.POST, instance=request.user)
            profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
            
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, 'Your profile has been updated!')
                return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)
    
    # Calculate statistics for dashboard
    total_predictions = prediction_history.count()
    unique_diseases = prediction_history.values('predicted_disease').distinct().count()
    avg_confidence = prediction_history.aggregate(Avg('confidence'))['confidence__avg'] or 0
    
    # Days since last prediction
    last_prediction = prediction_history.first()
    days_since_last = None
    if last_prediction:
        days_since_last = (timezone.now() - last_prediction.created_at).days
    
    # Prepare chart data for prediction trends (last 30 days)
    thirty_days_ago = timezone.now() - timedelta(days=30)
    daily_predictions = prediction_history.filter(
        created_at__gte=thirty_days_ago
    ).extra(
        select={'day': 'date(created_at)'}
    ).values('day').annotate(
        count=Count('id')
    ).order_by('day')
    
    # Create chart data
    prediction_chart_data = {
        'labels': [item['day'] for item in daily_predictions],
        'data': [item['count'] for item in daily_predictions]
    }
    
    # Disease distribution chart data
    disease_distribution = prediction_history.values('predicted_disease').annotate(
        count=Count('id')
    ).order_by('-count')[:8]  # Top 8 diseases
    
    disease_chart_data = {
        'labels': [item['predicted_disease'] for item in disease_distribution],
        'data': [item['count'] for item in disease_distribution]
    }
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'prediction_history': prediction_history,
        'unique_diseases': prediction_history.values('predicted_disease').distinct(),
        'avg_confidence': avg_confidence,
        'days_since_last': days_since_last,
        'prediction_chart_data': json.dumps(prediction_chart_data),
        'disease_chart_data': json.dumps(disease_chart_data),
    }
    
    return render(request, 'accounts/profile.html', context)

@login_required
def export_predictions(request, format_type):
    """Export user's prediction history in PDF or CSV format"""
    predictions = PredictionHistory.objects.filter(user=request.user)
    
    if format_type == 'csv':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{request.user.username}_predictions.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Date', 'Predicted Disease', 'Confidence (%)', 'Symptoms'])
        
        for prediction in predictions:
            symptoms_str = ', '.join(prediction.symptoms)
            writer.writerow([
                prediction.created_at.strftime('%Y-%m-%d %H:%M'),
                prediction.predicted_disease,
                f"{prediction.confidence:.2f}",
                symptoms_str
            ])
        
        return response
    
    elif format_type == 'pdf':
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{request.user.username}_predictions.pdf"'
        
        doc = SimpleDocTemplate(response, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title = Paragraph(f"Prediction History for {request.user.get_full_name() or request.user.username}", styles['Title'])
        story.append(title)
        story.append(Spacer(1, 12))
        
        # Create table data
        data = [['Date', 'Disease', 'Confidence', 'Symptoms']]
        for prediction in predictions:
            symptoms_str = ', '.join(prediction.symptoms[:3])  # Limit symptoms for space
            if len(prediction.symptoms) > 3:
                symptoms_str += f" (+{len(prediction.symptoms) - 3} more)"
            
            data.append([
                prediction.created_at.strftime('%Y-%m-%d'),
                prediction.predicted_disease,
                f"{prediction.confidence:.1f}%",
                symptoms_str
            ])
        
        # Create table
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(table)
        doc.build(story)
        
        return response
    
    return redirect('profile')

