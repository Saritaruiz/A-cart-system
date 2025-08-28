from django.urls import path
from .views import CartView, CartRemoveAllView

from django.urls import path
from .views import CartView, CartRemoveAllView, home

urlpatterns = [
    path('', home, name='home'),  # 👈 esta atiende "/"
    path('cart/', CartView.as_view(), name='cart_index'),
    path('cart/add/<str:product_id>', CartView.as_view(), name='cart_add'),
    path('cart/removeAll', CartRemoveAllView.as_view(), name='cart_removeAll'),
]


