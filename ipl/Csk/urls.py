from django.urls import path

from Csk.views import *

app_name = 'Csk'
urlpatterns = [
    path('Captain/', Captain, name='Captain'),
]