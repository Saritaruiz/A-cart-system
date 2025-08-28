from django.views import View
from django.shortcuts import render, redirect

from django.http import HttpResponse

def home(request):
    return HttpResponse("Bienvenido a la tienda 🛒")


class CartView(View):
    template_name = 'cart/index.html'

    def get(self, request):
        # Productos simulados
        products = {
            121: {'name': 'Tv Samsung', 'price': '1000'},
            11: {'name': 'Iphone', 'price': '2000'}
        }

        # Productos del carrito en sesión
        cart_products = {}
        cart_product_data = request.session.get('cart_product_data', {})

        for key, product in products.items():
            if str(key) in cart_product_data.keys():
                cart_products[key] = product

        view_data = {
            'title': 'Cart - Online Store',
            'subtitle': 'Shopping Cart',
            'products': products,
            'cart_products': cart_products
        }
        return render(request, self.template_name, view_data)

    def post(self, request, product_id):
        cart_product_data = request.session.get('cart_product_data', {})
        cart_product_data[product_id] = product_id
        request.session['cart_product_data'] = cart_product_data
        return redirect('cart_index')


class CartRemoveAllView(View):
    def post(self, request):
        if 'cart_product_data' in request.session:
            del request.session['cart_product_data']
        return redirect('cart_index')
