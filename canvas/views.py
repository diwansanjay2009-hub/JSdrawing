from django.shortcuts import render

# Create your views here.
from . import views
def artboard(request):
    return render(request, 'canvas.html')