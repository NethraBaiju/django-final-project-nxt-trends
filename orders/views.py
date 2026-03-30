from django.shortcuts import render, redirect
from .models import *
from store.models import Product, ProductVariant
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from users.utils import allowed_roles

# Create your views here.

@login_required
def cart_view(request):

    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)

    total = sum(
    Decimal(str(item.product.price)) * item.quantity
    for item in items)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


@login_required
def add_to_cart(request, id):

    print("ADD TO CART CALLED")

    if request.method == "POST":

        product = get_object_or_404(Product, id=id)

        color = request.POST.get("variant_color")
        size = request.POST.get("variant_size")

        # Try color variant
        variant = None

        if color:
            variant = ProductVariant.objects.filter(
                product=product,
                color=color
            ).first()

        # Try size variant
        if size:
            variant = ProductVariant.objects.filter(
                product=product,
                size=size
            ).first()

        if not variant:
            return redirect('product_detail', id=id)

        cart, _ = Cart.objects.get_or_create(
            user=request.user
        )

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            variant=variant
        )

        if not created:
            item.quantity += 1
            item.save()

        return redirect('cart')

    return redirect('product_detail', id=id)


@login_required
def checkout(request):

    cart = Cart.objects.get(user=request.user)

    items = CartItem.objects.filter(cart=cart)

    if not items.exists():
        return redirect('cart')

    total = sum(
        Decimal(item.product.price) * item.quantity
        for item in items
    )

    order = Order.objects.create(
        user=request.user,
        total_price=total
    )

    for item in items:

        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )

    items.delete()

    return redirect('order_history')


@login_required
def order_history(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'order_history.html',   # your existing file
        {'orders': orders}
    )

@login_required
def increase_qty(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.quantity += 1
    item.save()
    return redirect('cart')


@login_required
def decrease_qty(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')


@login_required
def remove_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart')


# Admin-only check
def admin_required(user):
    return user.is_staff

@user_passes_test(admin_required)
def admin_orders(request):

    orders = Order.objects.all().order_by('-created_at')

    return render(
        request,
        "admin_orders.html",
        {"orders": orders}
    )

@user_passes_test(admin_required)
def admin_orders(request):

    orders = Order.objects.all().order_by('-created_at')

    return render(
        request,
        "admin_orders.html",
        {"orders": orders}
    )

def update_order_status(request, order_id):

    order = Order.objects.get(id=order_id)

    if request.method == "POST":

        status = request.POST.get('status')

        order.status = status
        order.save()

    return redirect('admin_orders')