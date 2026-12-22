from django.urls import path
from pythoncourse.views import *

app_name='Python'
urlpatterns=[
    path('Course/',Course,name='Course'),
    path('index1/',index1,name='index1'),
]