from rest_framework import serializers
from .models import Image

class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ['id', 'url', 'description']
        extra_kwargs = {
            'id': {'required': True},
            'url': {'required': False},
            'description': {'required': False},
        }

class CreateImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ['url', 'description']
        extra_kwargs = {
            'url': {'required': True},
            'description': {'required': True},
        }