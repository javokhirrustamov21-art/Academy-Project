from django.shortcuts import render
from .models import Techer
from .models import Class

def room_view(request):
    classes = Class.objects.all()
    teachers = Techer.objects.all()
    return render(request, 'room.html', {'classes': classes, 'teachers': teachers})