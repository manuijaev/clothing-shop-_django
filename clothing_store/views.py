from django.shortcuts import render
from .models import ClothingItem

def home(request):
    clothing_items = ClothingItem.objects.all()
    return render(request, 'home.html', {'clothing_items': clothing_items})
