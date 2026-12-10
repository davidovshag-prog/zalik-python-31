from rest_framework import serializers
from .models import Product


# Серіалізатор перетворює дані в обидва боки:
# модель -> JSON (відповідь) і JSON -> модель (запит)
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product  # з якою моделлю працюємо
        fields = ['id', 'name', 'price', 'in_stock']  # які поля показуємо

    # Перевірка поля price: DRF викликає її автоматично за назвою validate_<поле>
    def validate_price(self, value):
        if value < 0:
            # Помилка перетворюється на відповідь 400 Bad Request
            raise serializers.ValidationError("Ціна не може бути від'ємною.")
        return value