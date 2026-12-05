from django.shortcuts import render


def index(request):
    return render(request, "learning_logs/index.html")

def about(request):
    return render(request, "learning_logs/about.html")