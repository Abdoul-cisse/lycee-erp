from django.urls import path
from dashboards import views

urlpatterns = [
    path('dashboard/', views.parent_dashboard, name='parent_dashboard'),
]
