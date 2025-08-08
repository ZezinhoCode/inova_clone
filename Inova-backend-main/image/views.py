from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Image
from .serializers import ImageSerializer, CreateImageSerializer

@api_view(['POST'])
def addImage(request):
    data = {
        'url': request.data.get('url'),
        'description': request.data.get('description')
    }

    serializer = CreateImageSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def editImage(request, image_id):
    image = get_object_or_404(Image, id=image_id)
    url = request.data.get('url')
    
    if url is None:
        return Response({"error": "URL não fornecida!"}, status=status.HTTP_400_BAD_REQUEST)

    if url:
        image.url = url
        image.save()
        serializer = ImageSerializer(image)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response({"error": "Imagem não adicionada!"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def removeImage(request, image_id):
    image = get_object_or_404(Image, id = image_id)
    image.delete()
    return Response({"message": "Imagem removida com sucesso!"}, status=status.HTTP_200_OK)

@api_view(['POST'])
def editDescription(request, image_id):
    image = get_object_or_404(Image, id=image_id)
    description = request.data.get('description')

    if description:
        image.description = description
        image.save()
        serializer = ImageSerializer(image)
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response({"error": "Descrição não editada!"}, status=status.HTTP_400_BAD_REQUEST)