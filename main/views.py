from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.urls import reverse
from .models import Product, Category, Order, Status, User


def login_view(request):
    next_url = request.GET.get('next') or request.POST.get('next') or reverse('product_list')
    if request.method == 'POST':
        login = request.POST.get('login')
        password = request.POST.get('password')
        try:
            user = User.objects.get(login=login, password=password)
            role_map = {1: 'admin', 2: 'manager', 3: 'user'}
            request.session['user_id'] = user.id
            request.session['username'] = user.name
            request.session['role'] = role_map.get(user.role_id, 'user')
            return redirect(next_url)
        except User.DoesNotExist:
            return render(request, 'login.html', {'error': 'Неверный логин или пароль', 'next': next_url})
    return render(request, 'login.html', {'next': next_url})


def logout_view(request):
    request.session.flush()
    return redirect('product_list')


def get_role(request):
    return request.session.get('role', 'guest')


def product_list(request):
    role = get_role(request)
    products = Product.objects.select_related('name', 'category', 'producer').all()
    categories = Category.objects.all()

    search = request.GET.get('search', '')
    category_id = request.GET.get('category', '')
    sort = request.GET.get('sort', '')

    if search:
        products = products.filter(
            Q(name__name__icontains=search) |
            Q(description__icontains=search) |
            Q(article__icontains=search)
        )
    if category_id:
        products = products.filter(category_id=category_id)
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')

    if role == 'guest':
        products = products.filter(count__gt=0)

    return render(request, 'product_list.html', {
        'products': products,
        'categories': categories,
        'search': search,
        'selected_category': category_id,
        'sort': sort,
    })


def order_list(request):
    role = get_role(request)
    if role not in ('manager', 'admin'):
        return redirect(f"{reverse('login')}?next={reverse('order_list')}")

    orders = Order.objects.select_related(
        'product', 'product__name', 'user', 'status', 'pickup_point'
    ).all()

    return render(request, 'order_list.html', {
        'orders': orders,
        'role': role,
    })


def order_create(request):
    role = get_role(request)
    if role != 'admin':
        return redirect('order_list')
    if request.method == 'POST':
        Order.objects.create(
            order_id=request.POST['order_id'],
            product_id=request.POST['product_id'],
            droduct_count=request.POST['droduct_count'],
            order_date=request.POST['order_date'],
            delivery_date=request.POST['delivery_date'],
            pickup_point_id=request.POST['pickup_point_id'],
            user_id=request.POST['user_id'],
            delivery_code=request.POST['delivery_code'],
            status_id=request.POST['status_id'],
        )
        return redirect('order_list')
    return redirect('order_list')


def order_edit(request, pk):
    role = get_role(request)
    if role != 'admin':
        return redirect('order_list')
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.order_id = request.POST['order_id']
        order.product_id = request.POST['product_id']
        order.droduct_count = request.POST['droduct_count']
        order.order_date = request.POST['order_date']
        order.delivery_date = request.POST['delivery_date']
        order.pickup_point_id = request.POST['pickup_point_id']
        order.user_id = request.POST['user_id']
        order.delivery_code = request.POST['delivery_code']
        order.status_id = request.POST['status_id']
        order.save()
        return redirect('order_list')
    return redirect('order_list')


def order_delete(request, pk):
    role = get_role(request)
    if role != 'admin':
        return redirect('order_list')
    order = get_object_or_404(Order, pk=pk)
    order.delete()
    return redirect('order_list')
