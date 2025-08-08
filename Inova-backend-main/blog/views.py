from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Post, Image, Category
from .serializers import PostSerializer, CreatePostSerializer
# Create your views here.

    
@api_view(['POST'])
def addPostImage(request, post_id):
    post = get_object_or_404(Post, postId=post_id)
    image_id = request.data.get('imageId')

    if post.imageId is not None:
        return Response({"error": "Post já tem uma imagem adicionada!"}, status=status.HTTP_400_BAD_REQUEST)


    if image_id:
        image = get_object_or_404(Image, id=image_id)
        
        post.imageId = image  # Salva o ID da imagem no cliente
        post.save()
        serializer = PostSerializer(post)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response({"error": "Imagem não adicionada ao post!"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def editPostImage(request, post_id):
    post = get_object_or_404(Post, postId=post_id)
    image_id = request.data.get('imageId')

    if post.imageId is None:
        return Response({"error": "Post não tem uma imagem adicionada!"}, status=status.HTTP_200_OK)


    if image_id:
        image = get_object_or_404(Image, id=image_id)
        
        post.imageId = image  # Salva o ID da imagem no cliente
        post.save()
        serializer = PostSerializer(post)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response({"error": "Imagem do post não foi editada!"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def removePostImage(request, post_id):
    post = get_object_or_404(Post, postId=post_id)

    if post.imageId is None:
        return Response({"error": "Post não possui imagem!"}, status=status.HTTP_400_BAD_REQUEST)
    
    post.imageId = None
    post.save()
    serializer = PostSerializer(post)
    return Response({"message": "Imagem removida do blog com sucesso!"}, status=status.HTTP_200_OK)

@api_view(['POST'])
def addPost(request):
    data = {
        'content': request.data.get('content'),
        'title': request.data.get('title')
    }

    serializer = CreatePostSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Post criado com sucesso!"}, status=status.HTTP_201_CREATED)
    
    return Response({"error": "Content do post não foi adicionado"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def editPost(request,post_id):
    post = get_object_or_404(Post, postId=post_id)
    content = request.data.get('content')

    if post.content is None:
        return Response({"error": "Post não tem content adicionado!"}, status=status.HTTP_400_BAD_REQUEST)

    if content:
        post.content = content
        post.save()
        serializer = PostSerializer(post)
        return Response({"message": "Post editada com sucesso!"}, status=status.HTTP_200_OK)
    return Response({"error": "Content do post não foi editado"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def removePost(request, post_id):
    post = get_object_or_404(Post, postId=post_id)
    post.delete()
    return Response({"message": "Content removido do blog com sucesso!"}, status=status.HTTP_200_OK)


@api_view(['POST'])
def editCategory(request, post_id):
    post = get_object_or_404(Post, postId=post_id)
    category = request.data.get('category')

    if post.category is None:
        return Response({"error": "Post não tem categoria adicionada!"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        category_enum = Category(category)
        post.category = category_enum.value  # Salva o valor da categoria
        post.save()

        serializer = PostSerializer(post)
        return Response({"message": "categoria editada com sucesso!"}, status=status.HTTP_200_OK)
        
    except ValueError:
        return Response({"error": "Categoria inválida!"}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def removeCategory(request, post_id):
    post = get_object_or_404(Post, postId=post_id)

    post.category = Category.NAO_CATEGORIZADO.value
    post.save()
    return Response({"message": "Categoria removida do blog com sucesso!"}, status=status.HTTP_200_OK)