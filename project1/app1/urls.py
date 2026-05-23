from django.contrib import admin
from django.urls import path
from app1.views import home,welcome

urlpatterns = [
    
    path("home1/",home),
    path("welcome/",welcome),
]