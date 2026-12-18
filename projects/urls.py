from django.urls import path
from projects.views import estimate_api, calibration_dashboard

urlpatterns = [
    path('estimate', estimate_api, name='estimate-api'),
    path('calibration/', calibration_dashboard, name='calibration-dashboard'),
]