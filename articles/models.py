from django.db import models
from django.utils.text import slugify

from django_ckeditor_5.fields import CKEditor5Field


class Category(models.Model):
    """Eixo tematico dos artigos. Espelha as categorias que ja existiam no app."""

    name = models.CharField('nome', max_length=60, unique=True)
    slug = models.SlugField('slug', max_length=70, unique=True, blank=True)
    icon = models.CharField(
        'icone',
        max_length=40,
        default='article',
        help_text='Chave do icone mapeada no app Flutter (ex.: health, healing, shield).',
    )
    order = models.PositiveIntegerField('ordem', default=0)

    class Meta:
        verbose_name = 'categoria'
        verbose_name_plural = 'categorias'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:70]
        super().save(*args, **kwargs)


class Article(models.Model):
    """Artigo educativo gerido pelo painel Web e consumido pelo app."""

    class Status(models.TextChoices):
        DRAFT = 'draft', 'Rascunho'
        PUBLISHED = 'published', 'Publicado'

    title = models.CharField('titulo', max_length=180)
    slug = models.SlugField('slug', max_length=200, unique=True, blank=True)
    summary = models.CharField(
        'resumo',
        max_length=300,
        help_text='Frase curta exibida na lista de conteudos do app.',
    )
    content = CKEditor5Field('conteudo', config_name='article')
    category = models.ForeignKey(
        Category,
        verbose_name='categoria',
        on_delete=models.PROTECT,
        related_name='articles',
    )
    cover = models.ImageField('capa', upload_to='covers/', blank=True, null=True)
    status = models.CharField(
        'situacao',
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
        help_text='Apenas artigos publicados aparecem no aplicativo.',
    )
    created_at = models.DateTimeField('criado em', auto_now_add=True)
    updated_at = models.DateTimeField('atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'artigo'
        verbose_name_plural = 'artigos'
        ordering = ['-updated_at']

    def __str__(self):
        return self.title

    @property
    def is_published(self):
        return self.status == self.Status.PUBLISHED

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:180] or 'artigo'
            slug = base
            counter = 2
            while Article.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)
