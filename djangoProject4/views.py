from django.shortcuts import render

def tweets(request):
    return render(request, 'forms.html')