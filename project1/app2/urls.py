from django.contrib import admin
from django.urls import path

from app2.views import Hello,world

urlpatterns = [
    
    path("hello/",Hello),
    path("world/",world),
]