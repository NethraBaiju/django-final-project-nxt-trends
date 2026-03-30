from django.shortcuts import render, get_object_or_404
from .models import *
from django.shortcuts import redirect
from django.http import JsonResponse


def home(request):

    query = request.GET.get('q')
    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    # 🔥 ONLY MAIN CATEGORIES (no parent)
    categories = Category.objects.filter(parent__isnull=True)

    return render(request, 'home.html', {
        'products': products,
        'categories': categories
    })


def search_products(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', None)

    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    if category_id:
        products = products.filter(category_id=category_id)

    # Return only top 10 results
    data = list(products.values('id', 'name')[:10])

    return JsonResponse(data, safe=False)


def category_view(request, id):

    category = get_object_or_404(Category, id=id)

    # 🔥 GET ALL SUB + SUB-SUB PRODUCTS
    products = Product.objects.filter(category=category)

    subcategories = category.subcategories.all()

    for sub in subcategories:
        products = products | Product.objects.filter(category=sub)
        for subsub in sub.subcategories.all():
            products = products | Product.objects.filter(category=subsub)

    return render(request, 'category.html', {
        'products': products,
        'category': category
    })


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    # Get distinct colors and sizes from variants
    colors = product.variants.values_list('color', flat=True).distinct()
    sizes = product.variants.values_list('size', flat=True).distinct()

    # Define your custom size order
    size_order = ['XS', 'S', 'M', 'L', 'XL', 'XXL', 'XXXL']

    # Sort sizes by this order; unknown sizes go to the end
    sorted_sizes = sorted(
        sizes,
        key=lambda s: size_order.index(s) if s in size_order else len(size_order)
    )

    return render(request, 'product_detail.html', {
        'product': product,
        'colors': colors,
        'sizes': sorted_sizes,
    })


def add_to_cart(request, id):

    if not request.user.is_authenticated:
        return redirect('/login/')

    product = Product.objects.get(id=id)

    variant_id = request.POST.get('variant_id')

    if variant_id:
        variant = ProductVariant.objects.get(id=variant_id)
    else:
        variant = None

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        variant=variant
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('/cart/')