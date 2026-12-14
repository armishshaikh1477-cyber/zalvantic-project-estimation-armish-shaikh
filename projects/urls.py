from django.urls import path
from projects.views import estimate_api

urlpatterns = [
    path('estimate', estimate_api, name='estimate-api'),
]
