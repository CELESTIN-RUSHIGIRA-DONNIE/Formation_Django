from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    name = False
    return render(request, 'index.html' , {'name_key': name})