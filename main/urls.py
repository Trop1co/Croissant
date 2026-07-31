from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('orders/', views.orders, name='orders'),
    path('profile/', views.profile, name='profile'),
    path('profile/settings/', views.profile_settings, name='profile_settings'),
    path('recipes/', views.recipe_list, name='recipes'),  # URL для страницы "Рецепты"
    path('cart/', views.cart, name='cart'),  # URL для страницы "Корзина"
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('update_cart/<int:product_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('login/', views.auth, name='login'),  # URL для страницы "Вход/Регистрация"
    path('register/', views.register, name='register'),
    path('logout/', views.log_out, name='logout'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('checkout/', views.checkout, name='checkout'),
    path('create-order/', views.create_order, name='create_order'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('payment/<int:order_id>/', views.payment, name='payment'),
]
