from django.urls import path
from . import views

urlpatterns = [

    # Authentication
    path('', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('logout/', views.logout_user, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Profile
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),

    # Menu & Cart
    path('menu/', views.menu, name='menu'),
    path('cart/', views.cart, name='cart'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),

    # Checkout
    path('checkout/', views.checkout, name='checkout'),
    path('place-order/', views.place_order, name='place_order'),

    # Orders
    path('orders/', views.orders, name='orders'),

    # Coupons
    path('coupons/', views.coupons, name='coupons'),

]