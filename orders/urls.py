from django.urls import path
from .views import CheckoutView, OrderConfirmationView

urlpatterns = [
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('confirmation/<int:pk>/', OrderConfirmationView.as_view(), name='order_confirmation'),
]
