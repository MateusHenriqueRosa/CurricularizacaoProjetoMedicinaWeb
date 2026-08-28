from rest_framework import serializers

from .models import Article, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'icon']


class ArticleListSerializer(serializers.ModelSerializer):
    """Payload enxuto para a listagem de conteudos no app."""

    category = CategorySerializer(read_only=True)

    class Meta:
        model = Article
        fields = [
            'id',
            'title',
            'slug',
            'summary',
            'category',
            'cover',
            'status',
            'updated_at',
        ]


class ArticleDetailSerializer(serializers.ModelSerializer):
    """Inclui o HTML do editor, usado na tela de detalhe e na escrita via API."""

    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
    )

    class Meta:
        model = Article
        fields = [
            'id',
            'title',
            'slug',
            'summary',
            'content',
            'category',
            'category_id',
            'cover',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['slug', 'created_at', 'updated_at']
