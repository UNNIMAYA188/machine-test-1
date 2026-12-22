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

@api_view(['POST'])
def add_food(request):
    food_data_obj=FoodSerializer(data=request.data)
    print(food_data_obj)
    if food_data_obj.is_valid():
        food_data_obj.save()
        return Response("food added successfully")
    return Response(food_data_obj.errors)

@api_view(['PUT'])
def update_food(request,id):
    food_data=Food.objects.get(food_id=id)
    food_data_obj=FoodSerializer(data=request.data,instance=food_data,partial=False)
    print(food_data_obj)
    if food_data_obj.is_valid():
        food_data_obj.save()
        return Response("update food succesfully")
    return Response(food_data_obj.errors)

@api_view(['DELETE'])
def delete_food(request,id):
    data=Food.objects.get(food_id=id)
    data.delete()
    return Response("food deleted successfully")

@api_view(['GET'])
def all_category(request):
    category_data=Category.objects.all()
    categoryserializer_obj=CategorySerializer(category_data,Many=True)
    category_json_data=categoryserializer_obj.data
    return Response(category_json_data)

@api_view(['GET'])
def single_category(request,id):
    category_data=Category.objects.get(category_id=id)
    categoryserializer_obj=CategorySerializer(category_data,Many=True)
    category_json_data=categoryserializer_obj.data
    return Response(category_json_data)

@api_view(['POST'])
def add_category(request):
    category_data_obj=CategorySerializer(data=request.data)
    print(category_data_obj)
    if category_data_obj.is_valid():
        category_data_obj.save()
        return Response("category added successfully")
    return Response(category_data_obj.errors)

@api_view(['PUT'])
def update_category(request,id):
    category_data=Category.objects.get(category_id=id)
    category_data_obj=CategorySerializer(data=request.data,instance=category_data,partial=False)
    print(category_data_obj)
    if category_data_obj.is_valid():
        category_data_obj.save()
        return Response("update category succesfully")
    return Response(category_data_obj.errors)

@api_view(['DELETE'])
def delete_category(request,id):
    data=Category.objects.get(category_id=id)
    data.delete()
    return Response("category deleted successfully")



# Create your views here.
