from django.urls import path
from .import views
urlpatterns=[
    path('',views.sum,name='sum'),
    path('result',views.result,name='result')
]