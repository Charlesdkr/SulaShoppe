from django.urls import path
from . import views

urlpatterns = [
    # Main Shop Pages
    path('', views.home_view, name='home'),
    path('search/', views.search_view, name='search'),
    
    # Product Detail and Cart Actions
    path('product/<int:product_id>/', views.product_detail_view, name='product_detail'), 
    
    # THIS IS THE MISSING PATTERN NAME: 'add_to_cart'
    path('add_to_cart/<int:product_id>/', views.add_to_cart_view, name='add_to_cart'), 
    
    # --- ADD THIS NEW CATEGORY PATH ---
    path('men/', views.men_category_view, name='men_category'),

path('women/', views.women_category_view, name='women_category'),
    
    # Product and Search
    path('search/', views.search_view, name='search'),
    path('product/<int:product_id>/', views.product_detail_view, name='product_detail'),
    # ... other paths

    # Checkout and Confirmation
    path('checkout/', views.checkout_view, name='checkout'),
    path('confirm/<int:order_id>/', views.confirm_view, name='confirm'),

    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]