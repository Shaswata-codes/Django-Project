from django.shortcuts import render

# Create your views here.

def all_shas(request):
    return render(request, 'all_shas.html')