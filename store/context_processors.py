from .models import Category

def category_menu(request):
    main_categories = Category.objects.filter(parent=None)
    return {
        'main_categories': main_categories
    }
