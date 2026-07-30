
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
