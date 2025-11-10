from django.core.management.base import BaseCommand
from api.models import MenuItem, Table, Inventory
from decimal import Decimal

class Command(BaseCommand):
    help = 'Creates test data for the restaurant management system'

    def handle(self, *args, **kwargs):
        # Create menu items
        menu_items = [
            {
                'name': 'Margherita Pizza',
                'description': 'Classic tomato and mozzarella pizza',
                'price': Decimal('12.99'),
                'category': 'Pizza',
                'is_available': True
            },
            {
                'name': 'Chicken Alfredo',
                'description': 'Creamy pasta with grilled chicken',
                'price': Decimal('15.99'),
                'category': 'Pasta',
                'is_available': True
            },
            {
                'name': 'Caesar Salad',
                'description': 'Fresh romaine lettuce with Caesar dressing',
                'price': Decimal('8.99'),
                'category': 'Salad',
                'is_available': True
            }
        ]

        for item in menu_items:
            MenuItem.objects.create(**item)
            self.stdout.write(f'Created menu item: {item["name"]}')

        # Create tables
        for i in range(1, 11):
            capacity = 4 if i <= 6 else 6
            Table.objects.create(
                table_number=i,
                capacity=capacity,
                is_occupied=False
            )
            self.stdout.write(f'Created table {i} with capacity {capacity}')

        # Create inventory items
        inventory_items = [
            {
                'item_name': 'Tomato Sauce',
                'quantity': 50,
                'unit': 'liters',
                'reorder_level': 10
            },
            {
                'item_name': 'Mozzarella Cheese',
                'quantity': 30,
                'unit': 'kg',
                'reorder_level': 5
            },
            {
                'item_name': 'Chicken Breast',
                'quantity': 40,
                'unit': 'kg',
                'reorder_level': 8
            }
        ]

        for item in inventory_items:
            Inventory.objects.create(**item)
            self.stdout.write(f'Created inventory item: {item["item_name"]}')