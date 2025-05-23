from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.article_list),
    path('article_create/', views.article_create),
    path('article_detail/<int:article_id>/', views.article_detail),
]
