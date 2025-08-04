from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('predict/', views.predict, name='predict'),
    path('about/', views.about, name='about'),
    path('train/', views.train_model, name='train_model'),
]
