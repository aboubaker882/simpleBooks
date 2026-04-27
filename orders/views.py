from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Order, OrderItem
from cart.utils import get_or_create_cart


class CheckoutView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        cart = get_or_create_cart(request)
        if not cart.items.exists():
            return redirect('cart_detail')
        return render(request, 'orders/checkout.html', {'cart': cart})

    def post(self, request):
        cart = get_or_create_cart(request)
        if not cart.items.exists():
            return redirect('cart_detail')

        address = request.POST.get('address', '')
        order = Order.objects.create(user=request.user, shipping_address=address)

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                book=item.book,
                quantity=item.quantity,
                price=item.book.price
            )
            # Deduct stock
            item.book.stock -= item.quantity
            item.book.save()

        cart.items.all().delete()
        return redirect('order_confirmation', pk=order.pk)


class OrderConfirmationView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, pk):
        try:
            order = Order.objects.get(pk=pk, user=request.user)
        except Order.DoesNotExist:
            return redirect('home')
        return render(request, 'orders/order_confirmation.html', {'order': order})
