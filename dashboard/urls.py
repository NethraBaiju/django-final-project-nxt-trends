from django.urls import path
from . import views
from .views import user_dashboard

urlpatterns = [

    path('admin/', views.admin_dashboard, name='admin_dashboard'),

    path('admin/orders/', views.admin_orders, name='admin_orders'),

    path('admin/products/', views.admin_products, name='admin_products'),

    path('admin/products/add/', views.add_product, name='add_product'),

    path('admin/products/edit/<int:product_id>/', views.add_product, name='edit_product'),

    path('admin/products/delete/<int:id>/',views.delete_product,name='delete_product'),

    path('admin/customers/', views.admin_customers, name='admin_customers'),

    path('admin/analytics/', views.admin_analytics, name='admin_analytics'),

    path('admin/settings/', views.admin_settings, name='admin_settings'),

    path('admin/category/add/', views.add_category, name='add_category'),

    path('admin/product/<int:product_id>/variant/', views.add_variant, name='add_variant'),

    path('admin/order/update/<int:id>/', views.update_order_status, name='update_order_status'),

    path('admin/categories/',views.admin_categories,name='admin_categories'),

    path('categories/edit/<int:id>/',views.edit_category,name='edit_category'),
    
    path('admin/category/delete/<int:id>/',views.delete_category,name='delete_category'),

    path('admin/customers/', views.admin_customers, name='admin_customers'),

    path('dashboard/user/', views.user_dashboard, name='user_dashboard'),

    path('user/', user_dashboard, name='user_dashboard'),

]