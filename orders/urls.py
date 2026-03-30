from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('cart/', cart_view, name='cart'),
    path('add/<int:id>/', add_to_cart, name='add_to_cart'),
    path('checkout/', checkout, name='checkout'),
    path('history/', order_history, name='order_history'),
    path('increase/<int:item_id>/', increase_qty, name='increase_qty'),
    path('decrease/<int:item_id>/', decrease_qty, name='decrease_qty'),
    path('remove/<int:item_id>/', remove_item, name='remove_item'),
    path('admin/orders/',admin_orders,name='admin_orders'),
    path('orders/',views.order_history,name='order_history'),
    path('admin/orders/update/<int:order_id>/',views.update_order_status,name='update_order_status'),
    
]
