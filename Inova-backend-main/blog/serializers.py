from rest_framework import serializers
from .models import Post

class CreatePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['title', 'content']
        extra_kwargs = {
            'title': {'required': True},
            'content': {'required': True},
        }

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['title', 'content', 'imageId', 'category']
        extra_kwargs = {
            'title': {'required': False},
            'content': {'required': False},
            'imageId': {'required': False},
            'category': {'required': False}
        }