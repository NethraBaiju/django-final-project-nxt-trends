from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from store.models import Product, ProductImage, ProductVariant, Category
from orders.models import Order, OrderItem
from django.contrib.auth import get_user_model
from users.models import CustomUser
from django.db.models import Sum, Count
from functools import wraps
User = get_user_model()
from django.db.models.functions import TruncDate, TruncMonth
from datetime import date

# 🔒 Strong Admin Check Decorator

def admin_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect('login')

        if request.user.role not in ["ADMIN", "STAFF"] \
           and not request.user.is_superuser:

            # Redirect normal users to store homepage
            return redirect('home')

        return view_func(request, *args, **kwargs)

    return wrapper

# 📊 ADMIN DASHBOARD


def admin_dashboard(request):

    # TOTAL SALES (Completed Orders)
    total_sales = (
        Order.objects
        .filter(status="DELIVERED")
        .aggregate(total=Sum("total_price"))
        ["total"] or 0
    )

    # TODAY SALES
    today = date.today()

    today_sales = (
        Order.objects
        .filter(
            status="DELIVERED",
            created_at__date=today
        )
        .aggregate(total=Sum("total_price"))
        ["total"] or 0
    )

    # ORDER COUNTS
    total_orders = Order.objects.count()

    pending_orders = (
        Order.objects
        .filter(status="PENDING")
        .count()
    )

    completed_orders = (
        Order.objects
        .filter(status="DELIVERED")
        .count()
    )

    # DAILY SALES CHART
    daily_sales = (
        Order.objects
        .filter(status="DELIVERED")
        .annotate(day=TruncDate("created_at"))
        .values("day")
        .annotate(total=Sum("total_price"))
        .order_by("day")
    )

    chart_labels = [
        str(item["day"])
        for item in daily_sales
    ]

    chart_data = [
        float(item["total"])
        for item in daily_sales
    ]

    # MONTHLY SALES
    monthly_sales = (
        Order.objects
        .filter(status="DELIVERED")
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(total=Sum("total_price"))
        .order_by("month")
    )

    month_labels = [
        str(item["month"])[:7]
        for item in monthly_sales
    ]

    month_data = [
        float(item["total"])
        for item in monthly_sales
    ]

    # TOP SELLING PRODUCTS
    top_products = (
        OrderItem.objects
        .values("product__name")
        .annotate(total_sold=Sum("quantity"))
        .order_by("-total_sold")[:5]
    )

    context = {

        "total_sales": total_sales,
        "today_sales": today_sales,

        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "completed_orders": completed_orders,

        "chart_labels": chart_labels,
        "chart_data": chart_data,

        "month_labels": month_labels,
        "month_data": month_data,

        "top_products": top_products,
    }


    return render(
        request,
        "admin.html",
        context
    )

@admin_required
def admin_orders(request):

    orders = Order.objects.all().order_by('-id')

    return render(request,
                  'admin_orders.html',
                  {'orders': orders})

@admin_required
def admin_products(request):

    products = Product.objects.all()

    return render(request,
                  'admin_products.html',
                  {'products': products})


@admin_required
def delete_product(request, id):

    product = get_object_or_404(Product, id=id)

    product.delete()

    return redirect('admin_products')

@admin_required
def admin_edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        # Update basic product info
        product.name = request.POST.get("name")
        product.description = request.POST.get("description")
        product.price = request.POST.get("price")
        product.category_id = request.POST.get("category")
        product.save()


        delete_images = request.POST.getlist("delete_images")
        if delete_images:
            ProductImage.objects.filter(id__in=delete_images).delete()

        # Handle new uploaded images
        if request.FILES.getlist("images"):
            for img_file in request.FILES.getlist("images"):
                ProductImage.objects.create(product=product, image=img_file)

        # Update variants
        colors = request.POST.get("colors", "")
        sizes = request.POST.get("sizes", "")

        # Clear old variants
        product.variants.all().delete()

        color_list = [c.strip() for c in colors.split(",") if c.strip()]
        size_list = [s.strip() for s in sizes.split(",") if s.strip()]

        # Create all combinations of color & size
        if color_list or size_list:
            for color in color_list or [None]:
                for size in size_list or [None]:
                    ProductVariant.objects.create(
                        product=product,
                        color=color,
                        size=size
                    )

        return redirect("product_detail", id=product.id)
    # GET request: show the form with existing data
    categories = Category.objects.all()
    
    context = {
        "product": product,"categories": categories
    }
    return render(request, "admin_edit_product.html", context)
    

@admin_required
def add_variant(request, product_id):

    product = Product.objects.get(id=product_id)

    if request.method == "POST":

        size = request.POST.get('size')
        color = request.POST.get('color')

        product.variants.create(
            size=size,
            color=color
        )

        return redirect('admin_products')

    return render(request, 'admin_add_variant.html', {
        'product': product
    })

@admin_required
def admin_analytics(request):

    total_sales = Order.objects.aggregate(Sum('total'))['total__sum'] or 0
    total_orders = Order.objects.count()

    return render(request, 'admin_analytics.html', {
        'sales': total_sales,
        'orders': total_orders
    })

@admin_required
def admin_settings(request):

    return render(request, 'admin_settings.html')

@admin_required
def add_category(request):

    categories = Category.objects.all()  # For parent dropdown

    if request.method == "POST":
        name = request.POST.get('name')
        parent_id = request.POST.get('parent')

        parent = Category.objects.get(id=parent_id) if parent_id else None

        Category.objects.create(
            name=name,
            parent=parent
        )

        return redirect('add_category')  # Or redirect to category list

    return render(request, 'dashboard/add_category.html', {
        'categories': categories
    })

@admin_required
def edit_category(request, id):

    category = Category.objects.get(id=id)

    categories = Category.objects.exclude(id=id)

    if request.method == "POST":

        name = request.POST.get('name')

        parent_id = request.POST.get('parent')

        parent = None

        if parent_id:
            parent = Category.objects.get(id=parent_id)

        category.name = name
        category.parent = parent

        category.save()

        return redirect('admin_categories')

    return render(
        request,
        'dashboard/edit_category.html',
        {
            'category': category,
            'categories': categories
        }
    )

@admin_required
def delete_category(request, id):

    category = Category.objects.get(id=id)

    category.delete()

    return redirect('admin_categories')


# Customers Page
@admin_required
def admin_customers(request):
    customers = User.objects.filter(role='USER') 
    return render(request, 'dashboard/customers.html', {'customers': customers})

def staff_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect('login')

        if request.user.role not in ["ADMIN", "STAFF"]:
            return redirect('/')

        return view_func(request, *args, **kwargs)

    return wrapper

@staff_required
def staff_dashboard(request):

    if request.user.role != 'STAFF':
        return redirect('/')

    return render(request, 'dashboard/staff.html')


@login_required
def user_dashboard(request):
    if request.user.role != "USER":
        return redirect('admin_dashboard')
    
    return redirect('home')


@admin_required
@admin_required
def add_product(request, product_id=None):
    categories = Category.objects.all()
    product = None
    unique_colors = []
    unique_sizes = []

    # ✅ If product_id is provided, fetch the product
    if product_id:
        product = get_object_or_404(Product, id=product_id)

        # Get unique colors and sizes for the edit form
        unique_colors = product.variants.values_list('color', flat=True).distinct()
        unique_sizes = product.variants.values_list('size', flat=True).distinct()

    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        description = request.POST.get("description")
        category_id = request.POST.get("category")

        if product:
            # 🔹 UPDATE existing product
            product.name = name
            product.price = price
            product.description = description
            product.category_id = category_id
            product.save()

            # Optional: clear old variants
            product.variants.all().delete()
        else:
            # 🔹 CREATE new product
            product = Product.objects.create(
                name=name,
                price=price,
                description=description,
                category_id=category_id
            )

        # Images
        images = request.FILES.getlist("images")
        for img in images:
            ProductImage.objects.create(product=product, image=img)

        # Variants
        colors = request.POST.getlist("variant_color[]")
        sizes = request.POST.getlist("variant_size[]")

        # Strip and remove empty strings
        colors = [c.strip() for c in colors if c.strip()]
        sizes = [s.strip() for s in sizes if s.strip()]

        # Clear old variants if editing
        if product_id:
            product.variants.all().delete()

        # Create all combinations of colors and sizes
        if colors or sizes:
            for color in colors or [None]:
                for size in sizes or [None]:
                    ProductVariant.objects.create(
                        product=product,
                        color=color,
                        size=size
                    )

        return redirect("admin_products")

    # ✅ Pass unique colors and sizes to the template
    return render(request, "dashboard/add_product.html", {
        "categories": categories,
        "product": product,
        "unique_colors": unique_colors,
        "unique_sizes": unique_sizes,
    })

@staff_required
def update_order_status(request, id):

    order = Order.objects.get(id=id)

    if request.method == "POST":
        status = request.POST.get('status')
        order.status = status
        order.save()

    return redirect('admin_orders')

@admin_required
def admin_categories(request):

    categories = Category.objects.filter(parent=None)

    return render(
        request,
        'admin_categories.html',
        {'categories': categories}
    )


