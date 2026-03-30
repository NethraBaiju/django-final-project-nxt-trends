from django.contrib import admin
from .models import Category, Product, ProductImage, ProductVariant


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'get_level', 'hierarchy_display']
    list_filter = ['parent']
    search_fields = ['name']

    def hierarchy_display(self, obj):
        if obj.parent:
            if obj.parent.parent:
                return f"{obj.parent.parent} → {obj.parent} → {obj.name}"
            return f"{obj.parent} → {obj.name}"
        return obj.name

    hierarchy_display.short_description = "Hierarchy"


admin.site.register(Category, CategoryAdmin)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 3


class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline, ProductVariantInline]


admin.site.register(Product, ProductAdmin)