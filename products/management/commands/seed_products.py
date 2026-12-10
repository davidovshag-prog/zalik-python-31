import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from products.models import Product


# Команда: python manage.py seed_products --count 10
# Заповнює базу демонстраційними товарами
class Command(BaseCommand):
    help = 'Заповнює базу демо-товарами'  # текст, який видно в python manage.py help

    # Описуємо параметр --count (за замовчуванням 10)
    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=10)

    # Основна логіка команди
    def handle(self, *args, **options):
        # Якщо товари вже є, нічого не додаємо
        if Product.objects.exists():
            self.stdout.write(self.style.WARNING('Товари вже є, нічого не додано.'))
            return

        count = options['count']  # скільки товарів створити
        for i in range(1, count + 1):
            Product.objects.create(
                name=f'Товар {i}',
                price=Decimal(random.randint(100, 10000)) / 10,  # випадкова ціна
                in_stock=random.choice([True, False]),  # випадково: є або немає в наявності
            )
        self.stdout.write(self.style.SUCCESS(f'Створено товарів: {count}'))