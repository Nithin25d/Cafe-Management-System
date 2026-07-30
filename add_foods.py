import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cafe_management.settings')
django.setup()

from cafe_management.cafe.models import Food

# Clear existing foods
Food.objects.all().delete()

# Add South Indian Foods
foods_data = [
    {"name": "Masala Dosa", "category": "South Indian", "price": 150.00},
    {"name": "Idli with Sambar", "category": "South Indian", "price": 100.00},
    {"name": "Vada", "category": "South Indian", "price": 80.00},
    {"name": "Uttapam", "category": "South Indian", "price": 140.00},
    {"name": "Pesarattu", "category": "South Indian", "price": 130.00},
    {"name": "Medu Vada", "category": "South Indian", "price": 90.00},
    {"name": "Chikhalali", "category": "South Indian", "price": 120.00},
    {"name": "Rasam Rice", "category": "South Indian", "price": 110.00},
]

for food in foods_data:
    Food.objects.create(food_name=food["name"], category=food["category"], price=food["price"], image="")
    print(f"Added {food['name']}")

print(f"\nTotal foods added: {Food.objects.count()}")
