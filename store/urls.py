
from django.urls import path,include
from .views import *

urlpatterns = [
    path("",home,name='home'),
    path('cart/',cart,name='cart'),
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),  
    path('orders/',orders,name='orders'),
    path('product/<int:id>/',product_detail,name='product_detail'),
    path('add-to-cart/<int:id>/', add_to_cart,  name='add_to_cart'),
    path('remove/<int:id>/',remove_cart,  name='remove_cart'),
    path('checkout/',checkout,name='checkout'),
]