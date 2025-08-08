from django.urls import path
from . import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('post/<int:post_id>/add-image/', views.addPostImage, name='add-post-image'),
    path('post/<int:post_id>/edit-image/', views.editPostImage, name='edit-post-image'),
    path('post/<int:post_id>/remove-image/', views.removePostImage, name='remove-post-image'),

    path('post/add-content/', views.addPost, name='add-post'),  
    path('post/<int:post_id>/edit-content/', views.editPost, name='edit-post'),
    path('post/<int:post_id>/remove-content/', views.removePost, name='remove-post'),

    path('post/<int:post_id>/edit-category/', views.editCategory, name='edit-post-category'),
    path('post/<int:post_id>/remove-category/', views.removeCategory, name='remove-post-category'),
]

urlpatterns = format_suffix_patterns(urlpatterns)