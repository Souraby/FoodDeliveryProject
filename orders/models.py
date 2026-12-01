from django.db import models

class FoodOrder(models.Model):
    customer_name = models.CharField(max_length=100)
    restaurant_name = models.CharField(max_length=100)
    food_item = models.CharField(max_length=100)
    quantity = models.IntegerField()
    total_price = models.FloatField()
    order_status = models.CharField(max_length=50)

    def __str__(self):
        return self.customer_name
