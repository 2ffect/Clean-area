from django.contrib import admin
from django.urls import path, include
from . import views


urlpatterns = [
  path('<str:keyword>/', views.filter_policies),
  path('policy_detail/<int:policy_id>/', views.policy_detail),
]
