from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import UserProfile, Food, Order, Coupon


# Register
def register(request):

    if request.method == "POST":
        try:
            name = request.POST.get('name', '').strip()
            email = request.POST.get('email', '').strip()
            mobile = request.POST.get('mobile', '').strip()
            address = request.POST.get('address', '').strip()
            password = request.POST.get('password', '').strip()
            confirm_password = request.POST.get('confirm_password', '').strip()

            if not all([name, email, mobile, address, password, confirm_password]):
                messages.error(request, "All fields are required.")
                return render(request, 'register.html', {
                    'name': name,
                    'email': email,
                    'mobile': mobile,
                    'address': address,
                })

            if password != confirm_password:
                messages.error(request, "Passwords do not match.")
                return render(request, 'register.html', {
                    'name': name,
                    'email': email,
                    'mobile': mobile,
                    'address': address,
                })

            if User.objects.filter(username=email).exists():
                messages.error(request, "Email already registered.")
                return render(request, 'register.html', {
                    'name': name,
                    'email': email,
                    'mobile': mobile,
                    'address': address,
                })

            user = User.objects.create_user(
                username=email,
                first_name=name,
                email=email,
                password=password
            )

            UserProfile.objects.create(
                user=user,
                mobile=mobile,
                address=address
            )
            
            messages.success(request, "Registration successful! Please login.")
            return redirect('login')
        except Exception as e:
            messages.error(request, f"Registration failed: {str(e)}")
            return render(request, 'register.html')

    return render(request, 'register.html')


# Login
def user_login(request):

    if request.method == "POST":
        try:
            email = request.POST.get('email', '').strip()
            password = request.POST.get('password', '').strip()

            if not email or not password:
                messages.error(request, "Email and password are required.")
                return render(request, 'login.html')

            user = authenticate(
                username=email,
                password=password
            )

            if user:
                login(request, user)
                messages.success(request, f"Welcome back, {user.first_name}!")
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid email or password.")
                return render(request, 'login.html')
        except Exception as e:
            messages.error(request, f"Login error: {str(e)}")
            return render(request, 'login.html')

    return render(request, 'login.html')


# Logout
def logout_user(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('login')


# Forgot Password
def forgot_password(request):
    return render(request, 'forgot_password.html')


# Dashboard
def dashboard(request):
    if not request.user.is_authenticated:
        messages.error(request, "Please login first.")
        return redirect('login')
    return render(request, 'dashboard.html')


# Profile
def profile(request):
    try:
        if not request.user.is_authenticated:
            return redirect('login')
        
        profile = UserProfile.objects.get(user=request.user)
        return render(request, 'profile.html', {'profile': profile})
    except UserProfile.DoesNotExist:
        messages.error(request, "Profile not found.")
        return redirect('dashboard')
    except Exception as e:
        messages.error(request, f"Error loading profile: {str(e)}")
        return redirect('dashboard')


# Edit Profile
def edit_profile(request):
    try:
        if not request.user.is_authenticated:
            return redirect('login')
        
        profile = UserProfile.objects.get(user=request.user)

        if request.method == "POST":
            mobile = request.POST.get('mobile', '').strip()
            address = request.POST.get('address', '').strip()
            
            if not mobile or not address:
                messages.error(request, "All fields are required.")
                return render(request, 'profile.html', {'profile': profile})

            profile.mobile = mobile
            profile.address = address
            profile.save()
            
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')

        return render(request, 'profile.html', {'profile': profile})
    except UserProfile.DoesNotExist:
        messages.error(request, "Profile not found.")
        return redirect('dashboard')
    except Exception as e:
        messages.error(request, f"Error updating profile: {str(e)}")
        return redirect('profile')


# Food Menu
def menu(request):
    try:
        foods = Food.objects.all()
        return render(request, 'menu.html', {'foods': foods})
    except Exception as e:
        messages.error(request, f"Error loading menu: {str(e)}")
        return render(request, 'menu.html', {'foods': []})


# Cart
def cart(request):
    return render(request, 'cart.html')


# Add to Cart
def add_to_cart(request, id):
    try:
        food = Food.objects.get(id=id)
        # Cart logic would be implemented here
        return redirect('cart')
    except Food.DoesNotExist:
        messages.error(request, "Food item not found.")
        return redirect('menu')
    except Exception as e:
        messages.error(request, f"Error adding to cart: {str(e)}")
        return redirect('menu')


# Checkout
def checkout(request):
    try:
        if not request.user.is_authenticated:
            return redirect('login')
        
        if request.method == "POST":
            # Checkout logic would be implemented here
            return redirect('orders')

        return render(request, 'checkout.html')
    except Exception as e:
        messages.error(request, f"Checkout error: {str(e)}")
        return render(request, 'checkout.html')


# Orders
def orders(request):
    try:
        if not request.user.is_authenticated:
            return redirect('login')
        
        orders = Order.objects.filter(user=request.user).order_by('-date')
        return render(request, 'orders.html', {'orders': orders})
    except Exception as e:
        messages.error(request, f"Error loading orders: {str(e)}")
        return render(request, 'orders.html', {'orders': []})


# Coupons
def coupons(request):
    try:
        coupons = Coupon.objects.all()
        return render(request, 'coupons.html', {'coupons': coupons})
    except Exception as e:
        messages.error(request, f"Error loading coupons: {str(e)}")
        return render(request, 'coupons.html', {'coupons': []})
# Place Order
def place_order(request):
    from django.http import JsonResponse
    try:
        if request.method == 'POST':
            if not request.user.is_authenticated:
                return JsonResponse({'success': False, 'error': 'Please login first'})
            
            food_id = request.POST.get('food_id', '').strip()
            food_name = request.POST.get('food_name', '').strip()
            quantity = request.POST.get('quantity', '1').strip()
            total = request.POST.get('total', '0').strip()
            address = request.POST.get('address', '').strip()
            phone = request.POST.get('phone', '').strip()
            
            if not all([food_id, food_name, quantity, total, address, phone]):
                return JsonResponse({'success': False, 'error': 'All fields are required'})
            
            try:
                order = Order.objects.create(
                    user=request.user,
                    food_name=food_name,
                    quantity=int(quantity),
                    total=float(total),
                    address=address,
                    mobile=phone,
                    payment_method="Cash on Delivery",
                    status="Confirmed"
                )
                
                return JsonResponse({'success': True, 'order_id': order.id})
            except Exception as e:
                return JsonResponse({'success': False, 'error': str(e)})
        
        return render(request, 'checkout.html')
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})
