from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Client, Image
from .serializers import ClientSerializer

@api_view(['POST'])
def addClientImage(request, client_id):
    client = get_object_or_404(Client, id=client_id)
    image_id = request.data.get('image_id')  # Usando request.data para obter dados da requisição

    if image_id:
        image = get_object_or_404(Image, id=image_id)
        client.imageId = image  # Salva o ID da imagem no cliente
        client.image = image.description  # Copia a descrição da imagem para o cliente
        client.save()
        serializer = ClientSerializer(client)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response({"error": "Imagem não adicionada ao cliente!"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def removeClientImage(request, client_id):
    client = get_object_or_404(Client, id=client_id)

    if client.imageId is None:
        return Response({"error": "Cliente não tem uma imagem adicionada!"}, status=status.HTTP_400_BAD_REQUEST)
    
    client.imageId = None
    client.image = ""
    client.save()
    
    return Response({"message": "Imagem removida do cliente com sucesso!"}, status=status.HTTP_200_OK)
