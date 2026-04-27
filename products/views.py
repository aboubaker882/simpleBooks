from django.views.generic import ListView, DetailView
from .models import Book, Category


class ProductsListView(ListView):
    model = Book
    template_name = 'products/product_list.html'
    context_object_name = 'produits'
    paginate_by = 12

    def get_queryset(self):
        qs = super().get_queryset()
        genre = self.request.GET.get('genre')
        if genre:
            qs = qs.filter(category__slug=genre)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['genres'] = Category.objects.all()
        ctx['selected_genre'] = self.request.GET.get('genre', '')
        return ctx


class ProductDetailsView(DetailView):
    template_name = 'products/product_detail.html'
    model = Book
    context_object_name = 'product'
