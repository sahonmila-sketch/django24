from django.shortcuts import render
from django.http import HttpResponse    
 
def take(request):
    return HttpResponse("Hello, world. You're at the take index.")      
def take2(request):
    return HttpResponse("Hello, world. You're at the take2 index.")
def take3(request):
    return HttpResponse("Hello, world. You're at the take3 index.")

# Create your views here.
