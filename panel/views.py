from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from articles.models import Article, Category

from .forms import ArticleForm


class ArticleListView(LoginRequiredMixin, ListView):
    model = Article
    template_name = 'panel/article_list.html'
    context_object_name = 'articles'
    paginate_by = 20

    def get_queryset(self):
        queryset = Article.objects.select_related('category')
        search = self.request.GET.get('q', '').strip()
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | Q(summary__icontains=search)
            )
        status = self.request.GET.get('status', '')
        if status in Article.Status.values:
            queryset = queryset.filter(status=status)
        category = self.request.GET.get('category', '')
        if category:
            queryset = queryset.filter(category__slug=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('q', '')
        context['status'] = self.request.GET.get('status', '')
        context['category'] = self.request.GET.get('category', '')
        context['categories'] = Category.objects.all()
        context['status_choices'] = Article.Status.choices
        context['total_published'] = Article.objects.filter(
            status=Article.Status.PUBLISHED
        ).count()
        context['total_draft'] = Article.objects.filter(
            status=Article.Status.DRAFT
        ).count()
        return context


class ArticleCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Article
    form_class = ArticleForm
    template_name = 'panel/article_form.html'
    success_url = reverse_lazy('panel:article_list')
    success_message = 'Artigo "%(title)s" criado com sucesso.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Novo artigo'
        return context


class ArticleUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = 'panel/article_form.html'
    success_url = reverse_lazy('panel:article_list')
    success_message = 'Artigo "%(title)s" atualizado com sucesso.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Editar artigo'
        return context


class ArticleDeleteView(LoginRequiredMixin, DeleteView):
    model = Article
    template_name = 'panel/article_confirm_delete.html'
    success_url = reverse_lazy('panel:article_list')

    def form_valid(self, form):
        from django.contrib import messages

        messages.success(
            self.request, f'Artigo "{self.object.title}" excluido. Ele sai do app na proxima atualizacao.'
        )
        return super().form_valid(form)
