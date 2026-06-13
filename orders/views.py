from django.shortcuts import redirect, render
from products.models import Product
from .models import Order, OrderItem


def checkout(request):

    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    cart = request.session.get('cart', {})

    if not cart:
        return redirect('/cart/')

    # STOCK VALIDATION
    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        if quantity > product.stock:
            return redirect('/cart/')

    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        total += product.price * quantity

    order = Order.objects.create(
        user=request.user,
        total_price=total
    )

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        OrderItem.objects.create(
            order=order,
            product_name=product.name,
            quantity=quantity,
            price=product.price
        )

        if product.stock >= quantity:
            product.stock -= quantity
            product.save()

    request.session['cart'] = {}

    return redirect('/orders/success/')


def order_history(request):

    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'orders/orders.html',
        {
            'orders': orders
        }
    )


def order_success(request):

    return render(
        request,
        'orders/success.html'
    )