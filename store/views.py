from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Product,Review

from django.db.models import Q

from django.db.models import Q

def home(request):
    category = request.GET.get('category')
    q = request.GET.get('q')
    sort_by = request.GET.get('sort')
    products = Product.objects.all()

    if q:
        products = products.filter(name__icontains=q)

    if category == 'Mobiles':
        products = products.filter(Q(name__icontains='iphone') | Q(name__icontains='samsung') | Q(name__icontains='oneplus') | Q(name__icontains='pixel') | Q(name__icontains='redmi') | Q(name__icontains='vivo'))
    elif category == 'Laptops':
        products = products.filter(Q(name__icontains='laptop') | Q(name__icontains='hp') | Q(name__icontains='dell') | Q(name__icontains='lenovo') | Q(name__icontains='macbook'))
    elif category == 'TVs':
        products = products.filter(Q(name__icontains='tv'))
    elif category == 'Accessories':
        products = products.filter(Q(name__icontains='boat') | Q(name__icontains='earbuds') | Q(name__icontains='watch') | Q(name__icontains='headphone') | Q(name__icontains='charger') | Q(name__icontains='mouse'))

    if sort_by == 'low':
        products = products.order_by('price')
    elif sort_by == 'high':
        products = products.order_by('-price')

    return render(request, 'store/home.html', {'products': products})

def detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/detail.html', {'product': product})

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        p = Product.objects.get(id=pid)
        items.append({'product': p, 'qty': qty, 'total': p.price * qty, 'subtotal': p.price * qty})
        total += p.price * qty
    return render(request, 'store/cart.html', {'items': items, 'total': total})

def signup_view(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        User.objects.create_user(username=u, password=p)
        return redirect('login')
    return render(request, 'store/signup.html')

def login_view(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'store/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def cart_view(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    items = []
    total = 0
    for p in products:
        qty = cart[str(p.id)]
        subtotal = p.price * qty
        total += subtotal
        items.append({'product': p, 'qty': qty, 'subtotal': subtotal})
    return render(request, 'store/cart.html', {'items': items, 'total': total})

def increase_qty(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

def decrease_qty(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        if cart[str(product_id)] > 1:
            cart[str(product_id)] -= 1
        else:
            del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('cart')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('cart')

def product_detail(request, pk):
    product = Product.objects.get(id=pk)
    reviews = Review.objects.filter(product=product)
    if request.method == 'POST':
        Review.objects.create(
            product=product,
            name=request.session.get('username', 'Guest'),
            rating=request.POST.get('rating'),
            comment=request.POST.get('comment')
        )
        return redirect('product_detail', pk=pk)
    return render(request, 'store/product_detail.html', {'product': product, 'reviews': reviews})

def checkout(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    items = []
    total = 0
    for p in products:
        qty = cart[str(p.id)]
        total += p.price * qty
        items.append({'product': p, 'qty': qty})
    discount = 0
    if request.method == 'POST' and request.POST.get('coupon') == 'TECH10':
        discount = total * 0.10
    total = total - discount
    if request.method == 'POST':
        orders = request.session.get('orders', [])
        username = request.session.get('username', 'guest')
        orders = request.session.get('orders_' + username, [])
        orders.append({'name': request.POST.get('name'), 'total': total, 'items': len(items)})
        request.session['orders_' + username] = orders
        request.session['orders'] = orders
        request.session['cart'] = {}
        
        return render(request, 'store/order_success.html', {'total': total, 'name': request.POST.get('name')})
    return render(request, 'store/checkout.html', {'items': items, 'total': total})

def wishlist(request):
    wishlist_ids = request.session.get('wishlist', [])
    products = Product.objects.filter(id__in=wishlist_ids)
    return render(request, 'store/home.html', {'products': products})

def add_to_wishlist(request, product_id):
    wishlist = request.session.get('wishlist', [])
    if product_id not in wishlist:
        wishlist.append(product_id)
    request.session['wishlist'] = wishlist
    return redirect('wishlist')

def remove_from_wishlist(request, product_id):
    wishlist = request.session.get('wishlist', [])
    if product_id in wishlist:
        wishlist.remove(product_id)
    request.session['wishlist'] = wishlist
    return redirect('wishlist')

def my_orders(request):
    username = request.session.get('username', 'guest')
    if username == 'guest':
        return redirect('login')
    orders = request.session.get('orders_' + username, [])
    return render(request, 'store/my_orders.html', {'orders': orders})
def buy_now(request, pk):
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session['cart'] = cart
    return redirect('checkout')

