from django.shortcuts import render
from .models import Food,Category
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import FoodSerializer
from .serializers import CategorySerializer

@api_view(['GET'])
def all_food(request):
    food_data=Food.objects.all()
    foodserializer_obj=FoodSerializer(food_data,Many=True)
    food_json_data=foodserializer_obj.data
    return Response(food_json_data)

@api_view(['GET'])
def single_food(request,id):
    food_data=Food.objects.get(food_id=id)
    foodserializer_obj=FoodSerializer(food_data,Many=True)
    food_json_data=foodserializer_obj.data
    return Response(food_json_data)
# Create your views here.
