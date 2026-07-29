from django.shortcuts import render

def home(request):
    return render(request, "demo_site.html")
