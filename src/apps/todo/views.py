from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.


def ping_view(request):
    return JsonResponse({'message': 'Pong!'})
