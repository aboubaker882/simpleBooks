from django.urls import path
from .views import CartDetailView, AddToCartView, RemoveFromCartView

urlpatterns = [
    path('', CartDetailView.as_view(), name='cart_detail'),
    path('add/<int:pk>/', AddToCartView.as_view(), name='add_cart'),
    path('remove/<int:pk>/', RemoveFromCartView.as_view(), name='remove_cart'),
]
