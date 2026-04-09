from post.serializers import PostSerializer, CategorySerializer
from post.models import Post, Category
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from post.permissions import IsOwnerOrReadOnly


class PostSetView(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsOwnerOrReadOnly, IsAuthenticated]
    