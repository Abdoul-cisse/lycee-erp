from django.urls import path
from dashboards import views

urlpatterns = [
    path('dashboard/', views.surveillant_dashboard, name='surveillant_dashboard'),
]
