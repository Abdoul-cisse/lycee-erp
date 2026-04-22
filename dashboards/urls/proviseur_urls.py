from django.urls import path
from dashboards import views

urlpatterns = [
    path('dashboard/', views.proviseur_dashboard, name='proviseur_dashboard'),
]
