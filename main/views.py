from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, ShoppingCart, User, CartItem, Recipe, Order
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.db import models
from django.db.models import Sum
from django.contrib import messages
from django.contrib.auth.models import User
import time

def menu(request):
    products = Product.objects.all()
    return render(request, 'main/menu.html', {'products': products})

def home(request):
    return render(request, 'main/home.html')

# Представление для страницы "Заказы"
def orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'main/orders.html', {'orders': orders})  # создадим шаблон orders.html

# Представление для страницы "Рецепты"
def recipe_list(request):
    recipes = Recipe.objects.all()  # Получаем все рецепты из базы данных
    context = {
        'recipes': recipes,
    }
    return render(request, 'main/recipes.html', context)

def get_cart_count(request):
    if request.user.is_authenticated:
        cart, created = ShoppingCart.objects.get_or_create(user=request.user)
        cart_count = cart.cart_items.aggregate(total_quantity=models.Sum('quantity'))['total_quantity'] or 0
    else:
        cart = request.session.get('cart', {})
        cart_count = sum(item['quantity'] for item in cart.values())

    return render(request, 'main/base.html', {'cart_count': cart_count})


def cart(request):
    if request.user.is_authenticated:
        # Получаем корзину пользователя
        cart, created = ShoppingCart.objects.get_or_create(user=request.user)
        cart_items = cart.cart_items.all()
        total_amount = sum(item.total_price for item in cart_items)

        # Подсчет общего количества товаров
        cart_count = cart.cart_items.aggregate(total_quantity=Sum('quantity'))['total_quantity'] or 0
    else:
        # Для неавторизованных пользователей берем корзину из сессии
        cart_items = []
        total_amount = 0.0
        cart_count = 0

        for product_id, data in request.session.get('cart', {}).items():
            try:
                product = Product.objects.get(ProductID=product_id)
                cart_items.append({
                    'product': product,
                    'quantity': data['quantity'],
                    'total_price': product.price * data['quantity'],
                })
                total_amount += product.price * data['quantity']
                cart_count += data['quantity']
            except Product.DoesNotExist:
                continue

    return render(request, 'main/cart.html', {
        'cart_items': cart_items,
        'total_amount': total_amount,
        'cart_count': cart_count,  # Передаем общее количество товаров
    })


def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, ProductID=product_id)

        # Для авторизованного пользователя
        if request.user.is_authenticated:
            cart, created = ShoppingCart.objects.get_or_create(user=request.user)
            cart_item, created = cart.cart_items.get_or_create(product=product)
            if not created:
                cart_item.quantity += 1
            cart_item.save()
            cart_count = cart.cart_items.aggregate(total_quantity=Sum('quantity'))['total_quantity'] or 0

        # Для анонимного пользователя
        else:
            cart = request.session.get('cart', {})
            if product_id in cart:
                cart[product_id]['quantity'] += 1
            else:
                cart[product_id] = {
                    'name': product.name,
                    'price': product.price,
                    'quantity': 1
                }
            request.session['cart'] = cart
            cart_count = sum(item['quantity'] for item in cart.values())

        # Если запрос AJAX (JavaScript)
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'message': 'Товар добавлен в корзину!', 'cart_count': cart_count})

        # Если форма отправлена без JavaScript, просто возвращаем сообщение
        return JsonResponse({'message': 'Товар добавлен в корзину!', 'cart_count': cart_count})

    return JsonResponse({'error': 'Invalid request'}, status=400)



def update_cart(request, product_id, action):
    if request.method == 'POST':
        if request.user.is_authenticated:
            # Получаем корзину пользователя
            cart, created = ShoppingCart.objects.get_or_create(user=request.user)
            cart_item = CartItem.objects.filter(cart=cart, product_id=product_id).first()

            if cart_item:
                if action == 'increase':
                    cart_item.quantity += 1
                    cart_item.save()
                elif action == 'decrease':
                    if cart_item.quantity > 1:
                        cart_item.quantity -= 1
                        cart_item.save()
                    else:
                        cart_item.delete()  # Удаляем товар, если количество становится 0
                elif action == 'remove':
                    cart_item.delete()  # Удаляем все экземпляры товара

        else:
            # Обработка корзины для неавторизованных пользователей
            cart = request.session.get('cart', {})
            if str(product_id) in cart:
                if action == 'increase':
                    cart[str(product_id)]['quantity'] += 1
                elif action == 'decrease':
                    if cart[str(product_id)]['quantity'] > 1:
                        cart[str(product_id)]['quantity'] -= 1
                    else:
                        del cart[str(product_id)]  # Убираем товар, если его количество становится 0
                elif action == 'remove':
                    del cart[str(product_id)]  # Удаляем все экземпляры товара
                request.session['cart'] = cart

    return redirect('cart')


def auth(request):
    if request.method == "POST":
        login_input = request.POST['login']
        password_input = request.POST['password']

        user = authenticate(request, username=login_input, password=password_input)

        if user is not None:
            login(request, user)
            return redirect('menu')
        else:
            # Передаем сообщение об ошибке в контексте
            return render(request, 'main/login.html', {'error_message': "Неправильный логин или пароль"})
    else:
        return render(request, 'main/login.html')

def log_out(request):
    logout(request)
    return redirect('login')
def register(request):
    if request.method == "POST":
        login = request.POST.get('login')
        email = request.POST.get('email')
        password = make_password(request.POST.get('password'))

        if not login or not email or not password:
            return render(request, "main/register.html", {"error": "Все поля обязательны для заполнения"})

        User.objects.create(login=login, email=email, password=password)
        return redirect('login')

    return render(request, "main/register.html")

def product_detail(request, product_id):
    product = get_object_or_404(Product, ProductID=product_id)
    promotions = product.promotion_set.all()  # Получаем все промоции, связанные с продуктом
    final_price = product.price

    # Если есть хотя бы одна промоция, берем первую и применяем скидку
    if promotions.exists():
        promotion = promotions.first()
        final_price *= (1 - promotion.discount / 100)

    context = {
        'product': product,
        'final_price': final_price,
    }
    return render(request, 'main/product_detail.html', context)
def profile(request):
    print(f"Пользователь: {request.user}")
    return render(request, 'main/profile.html')

def profile_settings(request):
    return render(request, 'main/profile_settings.html')

def payment_success(request):
    return render(request, 'main/payment_success.html')

@login_required
def checkout(request):
    # Получаем продукты из корзины, хранящейся в сессии
    cart_items = request.session.get('cart', [])
    products = Product.objects.filter(ProductID__in=cart_items)

    # Получаем данные пользователя
    user = request.user

    # Отображаем страницу оформления заказа
    return render(request, 'main/checkout.html', {
        'products': products,
        'user': user,
    })

@login_required
def create_order(request):
    if request.method == 'POST':
        # Получаем текущего пользователя
        user = request.user

        address = user.address

        # Получаем продукты из корзины
        cart_items = request.session.get('cart', [])
        products = Product.objects.filter(ProductID__in=cart_items)

        # Создаем новый заказ
        order = Order.objects.create(user=user, deliveryAddress=address)

        # Добавляем продукты в заказ
        for item_id in cart_items:
            product = Product.objects.get(id=item_id)
            order.products.add(product)

        # Сохраняем заказ
        order.save()

        # Очищаем корзину после создания заказа
        if user.is_authenticated:
            # Очищаем корзину из базы данных для авторизованных пользователей
            ShoppingCart.objects.filter(user=user).delete()
        else:
            # Очищаем корзину из сессии для неавторизованных пользователей
            request.session['cart'] = []  # Очищаем корзину

        # Перенаправляем на страницу оформления заказа
        return redirect('checkout')

    return redirect('cart')


@login_required
def payment(request, order_id):
    # Получаем текущего пользователя
    user = request.user
    # Получаем заказ по ID
    order = get_object_or_404(Order, OrderID=order_id, user=user)

    # Проверяем наличие адреса у пользователя
    address = user.address
    # Проверяем наличие продуктов в корзине
    cart_items = request.session.get('cart', [])
    if not cart_items:
        return redirect('cart')  # Перенаправляем на страницу корзины, если корзина пуста

    # Добавляем продукты в заказ, если они не были добавлены ранее
    for item_id in cart_items:
        product = get_object_or_404(Product, ProductID=item_id)
        order.products.add(product)

    # Помечаем заказ как оплаченный
    order.is_paid = True
    order.save()

    # Очищаем корзину после успешной "оплаты"
    if user.is_authenticated:
        ShoppingCart.objects.filter(user=user).delete()  # Очищаем корзину из базы данных
    else:
        request.session['cart'] = []  # Очищаем корзину из сессии

    # Перенаправляем на страницу успешной оплаты
    return redirect('payment_success')


@login_required
def profile_settings(request):
    # Получаем текущего пользователя
    user = request.user

    if request.method == 'POST':
        # Получаем данные из формы
        login = request.POST.get('login')
        email = request.POST.get('email')
        phoneNumber = request.POST.get('phone')
        address = request.POST.get('address')

        # Проверяем корректность данных и обновляем профиль
        errors = []

        if not login.strip():
            errors.append("Имя пользователя не может быть пустым.")
        if not email.strip():
            errors.append("Электронная почта не может быть пустой.")

        if errors:
            for error in errors:
                messages.error(request, error)
        else:
            try:
                user.login = login  # Обновляем имя пользователя
                user.email = email    # Обновляем email

                # Обновляем дополнительные поля, если они есть в пользовательской модели
                if hasattr(user, 'profile'):
                    user.profile.phone_number = phoneNumber
                    user.profile.address = address
                    user.profile.save()
                else:
                    # Если профиль реализован как часть основной модели User
                    user.phoneNumber = phoneNumber
                    user.address = address

                user.save()
                messages.success(request, "Изменения успешно сохранены.")
                return redirect('profile_settings')
            except Exception as e:
                messages.error(request, f"Ошибка при сохранении изменений: {str(e)}")

    # Передаём текущие данные в форму
    return render(request, 'main/profile_settings.html', {
        'user': user
    })