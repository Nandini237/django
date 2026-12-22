from django.urls import path

from Rcb.views import *

app_name = 'Rcb'
urlpatterns = [
    path('Captain/', Captain, name='Captain'),
    path('ViceCaptain/',ViceCaptain,name='ViceCaptain')
]