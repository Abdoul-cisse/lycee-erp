from django.urls import path
from dashboards import views

urlpatterns = [
    path('dashboard/', views.professeur_dashboard, name='professeur_dashboard'),
]
