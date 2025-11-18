from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('food/<int:pk>/', views.detail, name='detail'),
    path('ranking/', views.ranking, name='ranking'),
    path('contact/', views.contact, name='contact'),
]
