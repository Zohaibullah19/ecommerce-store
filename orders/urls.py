from django.urls import path
from .views import checkout, order_history, order_success

urlpatterns = [
    path('', order_history, name='orders'),
    path('checkout/', checkout, name='checkout'),
    path('success/', order_success, name='order_success'),
]