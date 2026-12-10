from django.db import models


# Модель Product описує таблицю "товари" в базі даних
class Product(models.Model):
    name = models.CharField(max_length=200)  # назва товару (текст до 200 символів)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # ціна: до 10 цифр, 2 знаки після коми
    in_stock = models.BooleanField(default=True)  # чи є товар в наявності (True/False)

    # Те, що показується, коли товар виводиться як текст (наприклад, в адмінці)
    def __str__(self):
        return self.name