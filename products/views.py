from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Review


def home(request):

    query = request.GET.get('q')
    category = request.GET.get('category')
    sort = request.GET.get('sort')

    products = Product.objects.all().order_by('-created_at')

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    if category and category != "All":
        products = products.filter(
            category=category
        )

    # SORTING SECTION
    if sort == "price_low":
        products = products.order_by('price')

    elif sort == "price_high":
        products = products.order_by('-price')

    elif sort == "name":
        products = products.order_by('name')

    paginator = Paginator(products, 12)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'home.html',
        {
            'products': page_obj
        }
    )


def product_detail(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if request.method == "POST":

        if request.user.is_authenticated:

            rating = request.POST.get("rating")
            comment = request.POST.get("comment")

            Review.objects.create(
                product=product,
                user=request.user,
                rating=rating,
                comment=comment
            )

            return redirect(
                'product_detail',
                product_id=product.id
            )

    reviews = Review.objects.filter(
        product=product
    ).order_by('-created_at')

    return render(
        request,
        'product_detail.html',
        {
            'product': product,
            'reviews': reviews
        }
    )