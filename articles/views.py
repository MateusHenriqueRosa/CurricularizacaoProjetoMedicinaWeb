from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Article, Category
from .serializers import (
    ArticleDetailSerializer,
    ArticleListSerializer,
    CategorySerializer,
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = None


class ArticleViewSet(viewsets.ModelViewSet):
    """CRUD completo. Leitura publica (app), escrita apenas autenticada.

    O app substitui a lista inteira a cada leitura, entao artigo excluido ou
    despublicado some da tela sem precisar de endpoint de tombstone.
    """

    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['title', 'summary']
    pagination_class = None

    def get_queryset(self):
        queryset = Article.objects.select_related('category')
        user = self.request.user
        if not (user and user.is_authenticated):
            queryset = queryset.filter(status=Article.Status.PUBLISHED)
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category__slug=category)
        return queryset

    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleDetailSerializer
