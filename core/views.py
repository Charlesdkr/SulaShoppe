from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout
# Removed login_required import/use for wireframing simplicity

# --- 1. Authentication Views ---

def login_view(request):
    """ Handles user login. """
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            context = {'error_message': 'Invalid username or password.'}
            return render(request, 'core/login.html', context)
            
    return render(request, 'core/login.html')

def logout_view(request):
    """ Logs the user out. """
    logout(request)
    return redirect('home')


# --- 2. Main Shop Views ---

def home_view(request):
    """ Product listing page with expanded mock data. """
    products = [
        {'id': 101, 'name': 'Classic Fit T-Shirt', 'price': 35.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/F3F4F6/374151?text=Tee'},
        {'id': 102, 'name': 'Slim-Fit Denim Jeans', 'price': 89.99, 'is_sale': False, 'image': 'https://placehold.co/400x500/D1D5DB/374151?text=Jeans'},
        {'id': 103, 'name': 'Wool Blend Overcoat', 'price': 199.50, 'is_sale': True, 'original_price': 250.00, 'image': 'https://placehold.co/400x500/9CA3AF/374151?text=Coat'},
        {'id': 104, 'name': 'Leather Backpack', 'price': 120.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/E5E7EB/374151?text=Bag'},
        {'id': 105, 'name': 'Premium Cotton Hoodie', 'price': 65.00, 'is_sale': True, 'original_price': 80.00, 'image': 'https://placehold.co/400x500/4B5563/F9FAFB?text=Hoodie'},
        {'id': 106, 'name': 'Running Sneakers', 'price': 110.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/1F2937/F9FAFB?text=Shoes'},
        {'id': 107, 'name': 'Striped Polo Shirt', 'price': 45.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/F9FAFB/374151?text=Polo'},
        {'id': 108, 'name': 'Classic Aviator Sunglasses', 'price': 25.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/9CA3AF/F9FAFB?text=Shades'},
        {'id': 109, 'name': 'Formal Oxford Shirt', 'price': 75.00, 'is_sale': True, 'original_price': 95.00, 'image': 'https://placehold.co/400x500/D1D5DB/1F2937?text=Oxford'},
        {'id': 110, 'name': 'Smart Watch Ultra', 'price': 299.99, 'is_sale': False, 'image': 'https://placehold.co/400x500/222222/FFFFFF?text=Watch'},
        {'id': 111, 'name': 'Soft Knit Sweater', 'price': 55.00, 'is_sale': True, 'original_price': 70.00, 'image': 'https://placehold.co/400x500/C0C0C0/333333?text=Sweater'},
        {'id': 112, 'name': 'Travel Duffle Bag', 'price': 95.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/808080/FFFFFF?text=Duffle'},
        {'id': 113, 'name': 'High-Waisted Leggings', 'price': 39.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/555555/EEEEEE?text=Leggings'},
        {'id': 114, 'name': 'Bluetooth Headphones', 'price': 149.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/333333/F0F0F0?text=Audio'},
        {'id': 115, 'name': 'Cashmere Scarf', 'price': 79.00, 'is_sale': True, 'original_price': 110.00, 'image': 'https://placehold.co/400x500/AAAAAA/111111?text=Scarf'},
        {'id': 116, 'name': 'V-Neck Dress', 'price': 60.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/FFD700/000000?text=Dress'},
        {'id': 117, 'name': 'Workout Shorts', 'price': 30.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/40E0D0/333333?text=Shorts'},
        {'id': 118, 'name': 'Rain Jacket', 'price': 85.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/00008B/FFFFFF?text=Raincoat'},
    ]
    context = {'products': products}
    return render(request, 'core/home.html', context)


# --- NEW VIEW FOR MEN'S CATEGORY ---
def men_category_view(request):
    """ Product listing page for the Men's category, rendering men.html. """
    # Selecting items that would logically be Men's from the mock data
    men_products = [
        {'id': 101, 'name': 'Classic Fit T-Shirt', 'price': 35.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/F3F4F6/374151?text=Tee'},
        {'id': 102, 'name': 'Slim-Fit Denim Jeans', 'price': 89.99, 'is_sale': False, 'image': 'https://placehold.co/400x500/D1D5DB/374151?text=Jeans'},
        {'id': 103, 'name': 'Wool Blend Overcoat', 'price': 199.50, 'is_sale': True, 'original_price': 250.00, 'image': 'https://placehold.co/400x500/9CA3AF/374151?text=Coat'},
        {'id': 104, 'name': 'Leather Backpack', 'price': 120.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/E5E7EB/374151?text=Bag'},
        {'id': 105, 'name': 'Premium Cotton Hoodie', 'price': 65.00, 'is_sale': True, 'original_price': 80.00, 'image': 'https://placehold.co/400x500/4B5563/F9FAFB?text=Hoodie'},
        {'id': 106, 'name': 'Running Sneakers', 'price': 110.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/1F2937/F9FAFB?text=Shoes'},
        {'id': 107, 'name': 'Striped Polo Shirt', 'price': 45.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/F9FAFB/374151?text=Polo'},
        {'id': 108, 'name': 'Classic Aviator Sunglasses', 'price': 25.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/9CA3AF/F9FAFB?text=Shades'},
        {'id': 109, 'name': 'Formal Oxford Shirt', 'price': 75.00, 'is_sale': True, 'original_price': 95.00, 'image': 'https://placehold.co/400x500/D1D5DB/1F2937?text=Oxford'},
        {'id': 110, 'name': 'Smart Watch Ultra', 'price': 299.99, 'is_sale': False, 'image': 'https://placehold.co/400x500/222222/FFFFFF?text=Watch'},
        {'id': 111, 'name': 'Soft Knit Sweater', 'price': 55.00, 'is_sale': True, 'original_price': 70.00, 'image': 'https://placehold.co/400x500/C0C0C0/333333?text=Sweater'},
        {'id': 112, 'name': 'Travel Duffle Bag', 'price': 95.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/808080/FFFFFF?text=Duffle'},
        {'id': 117, 'name': 'Workout Shorts', 'price': 30.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/40E0D0/333333?text=Shorts'},
        {'id': 118, 'name': 'Rain Jacket', 'price': 85.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/00008B/FFFFFF?text=Raincoat'},
    ]

    context = {
        'products': men_products,
        'category_name': 'Men'
    }
    # Renders the new men.html template as requested
    return render(request, 'core/men.html', context)
# --- END NEW VIEW ---

def women_category_view(request):
    """
    Renders the Women's category page.
    Filters products for the 'Women' category if a model exists.
    """
    # Placeholder product data (replace with actual database query later)
    products_data = [
        {'id': 101, 'name': 'High-Rise Denim', 'price': 79.99, 'image': 'https://placehold.co/400x500/F3F4F6/374151?text=Women+Jeans'},
        {'id': 102, 'name': 'Floral Midi Dress', 'price': 89.50, 'image': 'https://placehold.co/400x500/F3F4F6/374151?text=Women+Dress', 'is_sale': True, 'original_price': 120.00},
        {'id': 103, 'name': 'Athletic Leggings', 'price': 45.00, 'image': 'https://placehold.co/400x500/F3F4F6/374151?text=Women+Sportswear'},
        {'id': 104, 'name': 'Knit Sweater', 'price': 55.00, 'image': 'https://placehold.co/400x500/F3F4F6/374151?text=Women+Knit'},
    ]

    context = {
        'products': products_data,
        'category_name': 'Women',
    }
    return render(request, 'core/women.html', context)

def search_view(request):
    """ Handles the general search bar. """
    query = request.GET.get('q') 
    context = {
        'query': query,
        'search_results': True,
        'products': [{'id': 1, 'name': f'Search Result for {query}', 'price': 50.00, 'is_sale': False, 'image': 'https://placehold.co/400x500/cccccc/333333?text=Search+Item'}],
    }
    return render(request, 'core/home.html', context)


def product_detail_view(request, product_id):
    """ Displays a single product using its ID. """
    context = {
        'product': {'id': product_id, 'name': f'Premium Item #{product_id}', 'description': 'A high-quality item.', 'price': 99.99}
    }
    return render(request, 'core/product.html', context)


# --- 3. Checkout Views ---

def checkout_view(request):
    """ Displays the checkout form and processes order submission. """
    if request.method == 'POST':
        order_id = 12345 
        return redirect('confirm', order_id=order_id)
        
    context = {'cart_total': 189.98}
    return render(request, 'core/checkout.html', context)

def confirm_view(request, order_id):
    """ Order confirmation and thank you page. """
    context = {'order_id': order_id}
    return render(request, 'core/confirm.html', context)

def add_to_cart_view(request, product_id):
    """ Handles POST request for adding item and redirects to checkout. """
    if request.method == 'POST':
        # This will now definitely redirect without login check
        return redirect('checkout')
        
    return redirect('product_detail', product_id=product_id)
