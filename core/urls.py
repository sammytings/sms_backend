from django.urls import path
from .views import receive_sms_api

urlpatterns = [
    path('receive/', receive_sms_api, name='receive_sms'),
]