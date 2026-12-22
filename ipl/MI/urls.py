from dajngo import path

from views.MI import *

app_name ='MI'
urlpatterns =[
    path('Captain/', Captain, name='Captain'),
]