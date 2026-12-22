from django.db import models

class Category(models.Model):
    Category_id=models.AutoField(primary_key=True)
    category_name=models.CharField(max_length=20)

class Food(models.Model):
    food_id=models.AutoField(primary_key=True)
    food_name=models.CharField(max_length=20)
    food_price=models.IntegerField()
    food_image=models.ImageField(upload_to="pic")
    food_category=models.ForeignKey(Category,on_delete=models.CASCADE)    

# Create your models here.
