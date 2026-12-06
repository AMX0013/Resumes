"""
URL configuration for playground_project.
"""
from django.urls import path, include

urlpatterns = [
    path('api/', include('tickets.urls')),
]
