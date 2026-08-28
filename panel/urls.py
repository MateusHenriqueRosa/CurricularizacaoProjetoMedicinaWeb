from django.urls import path

from .views import (
    ArticleCreateView,
    ArticleDeleteView,
    ArticleListView,
    ArticleUpdateView,
)

app_name = 'panel'

urlpatterns = [
    path('', ArticleListView.as_view(), name='article_list'),
    path('artigos/novo/', ArticleCreateView.as_view(), name='article_create'),
    path('artigos/<int:pk>/editar/', ArticleUpdateView.as_view(), name='article_update'),
    path('artigos/<int:pk>/excluir/', ArticleDeleteView.as_view(), name='article_delete'),
]
