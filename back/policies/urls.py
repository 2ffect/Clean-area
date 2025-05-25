from django.contrib import admin
from django.urls import path, include
from . import views


urlpatterns = [
  # path('save/', views.save_policies),
  path('<str:keyword>/', views.filter_policies)
]
