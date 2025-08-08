from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

urlpatterns = [
    path('images/add/', views.addImage, name='add-image'),
    path('images/<int:image_id>/edit/', views.editImage, name='edit-image'),
    path('images/<int:image_id>/remove/', views.removeImage, name='remove-image'),  
    path('images/<int:image_id>/edit-description/', views.editDescription, name='edit-description'),
]