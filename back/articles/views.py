from django.shortcuts import render
from .serializers import ArticleListSerializer, ArticleCreateSerializer
from .models import Article

from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
# Create your views here.

# 게시글 조회, 비로그인도 가능
@api_view(['GET'])
def article_list(request):
    articles = Article.objects.all()
    serializers = ArticleListSerializer(articles, many=True)
    return Response(serializers.data)
    
# 게시글 작성 로그인 해야 가능
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def article_create(request):
    serializer = ArticleCreateSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
      serializer.save(user=request.user)
      return Response(serializer.data, status=status.HTTP_201_CREATED)
    

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def article_detail(request, article_id):
    article = Article.objects.get(id=article_id)

    if request.method == 'GET':
        serializer = ArticleCreateSerializer(article)
        return Response(serializer.data)

    # 수정 또는 삭제는 작성자만 가능
    if request.user != article.user:
        return Response({'error': '게시글 수정/삭제는 작성자만 가능합니다.'},
                        status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'PUT':
        serializer = ArticleCreateSerializer(instance=article, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    if request.method == 'DELETE':
        article.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)