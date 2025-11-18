from django.shortcuts import render, get_object_or_404
from .models import Food

def index(request):
    foods = Food.objects.all()
    return render(request, 'foods/index.html', {'foods': foods})

def detail(request, pk):
    food = get_object_or_404(Food, pk=pk)
    return render(request, 'foods/detail.html', {'food': food})

def ranking(request):
    foods = Food.objects.order_by('-likes')[:5]
    return render(request, 'foods/ranking.html', {'foods': foods})

def contact(request):
    return render(request, 'foods/contact.html')
