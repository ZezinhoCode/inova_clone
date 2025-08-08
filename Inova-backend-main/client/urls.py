from django.urls import path
from . import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('add-image/<int:client_id>/', views.addClientImage, name='add-client-image'),
    path('remove-image/<int:client_id>/', views.removeClientImage, name='remove-client-image')
]

urlpatterns = format_suffix_patterns(urlpatterns)