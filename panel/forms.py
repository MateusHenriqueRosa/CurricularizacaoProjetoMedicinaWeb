from django import forms

from articles.models import Article


class ArticleForm(forms.ModelForm):
    """O CKEditor5Field ja injeta o widget do editor no campo `content`."""

    class Meta:
        model = Article
        fields = ['title', 'summary', 'category', 'cover', 'status', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Ex.: Colica e dor pelvica'}),
            'summary': forms.TextInput(
                attrs={'placeholder': 'Uma frase curta que aparece na lista do app'}
            ),
        }
