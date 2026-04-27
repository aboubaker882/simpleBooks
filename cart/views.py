from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from products.models import Book
from .models import CartItem
from .utils import get_or_create_cart


class CartDetailView(View):
    def get(self, request):
        cart = get_or_create_cart(request)
        return render(request, 'cart/cart_detail.html', {'cart': cart})


class AddToCartView(View):
    def post(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        quantity = int(request.POST.get('quantity', 1))

        if quantity < 1:
            return redirect(f"/products/product/{pk}?error=Invalid quantity")
        if quantity > book.stock:
            return redirect(f"/products/product/{pk}?error=Not enough stock")

        cart = get_or_create_cart(request)
        item, created = CartItem.objects.get_or_create(cart=cart, book=book)
        if not created:
            item.quantity += quantity
        else:
            item.quantity = quantity
        item.save()
        return redirect('cart_detail')


class RemoveFromCartView(View):
    def post(self, request, pk):
        cart = get_or_create_cart(request)
        item = get_object_or_404(CartItem, pk=pk, cart=cart)
        item.delete()
        return redirect('cart_detail')
