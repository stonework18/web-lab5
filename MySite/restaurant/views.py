from django.shortcuts import render
from .models import Dish, MenuCategory # Импортируем модели

def index(request):
    # Получаем все из базы данных
    dishes = Dish.objects.all() 
    
    # Передаем в шаблон index.html
    context = {
        'title': 'Меню ресторана',
        'dishes': dishes,
    }
    return render(request, 'index.html', context)