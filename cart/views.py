from urllib import request

from django.shortcuts import render, redirect
from products.models import Product


def add_to_cart(request, product_id):

    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart

    return redirect(request.META.get('HTTP_REFERER', '/'))


def remove_from_cart(request, product_id):

    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart

    return redirect('/cart/')

def decrease_quantity(request, product_id):

    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:

        cart[product_id] -= 1

        if cart[product_id] <= 0:
            del cart[product_id]

    request.session['cart'] = cart

    return redirect('/cart/')
def cart_view(request):

    cart = request.session.get('cart', {})

    products = []
    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity

        total += subtotal

        products.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    shipping = 5

    grand_total = total + shipping

    return render(
        request,
        'cart.html',
        {
            'products': products,
            'total': total,
            'shipping': shipping,
            'grand_total': grand_total
        }
    )