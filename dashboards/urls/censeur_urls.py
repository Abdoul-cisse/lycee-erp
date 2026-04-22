from django.urls import path
from dashboards import views

urlpatterns = [
    path('dashboard/', views.censeur_dashboard, name='censeur_dashboard'),
]
