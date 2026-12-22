from django.urls import path
from javacourse.views import *

app_name='Java'
urlpatterns=[
    path('Course/',Course,name='Course'),
    path('index2/',index2,name='index2'),
]