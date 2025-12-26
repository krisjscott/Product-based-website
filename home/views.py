from django.shortcuts import render, HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages
# Create your views here.
def index(request):
    return render(request,'index.html')
 
# def index(request):
    # return HttpResponse("This is homepage")

def about(request):
    # return HttpResponse("This is about")
  
    return render(request,'about.html')


def services(request):
    # return HttpResponse("This is service")
    return render(request,'services.html')
def history(request):
    # return HttpResponse("This is service")
    return render(request,'history.html')

def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        contact=Contact(name=name,email=email,phone=phone, date=datetime.today())
        contact.save()
        messages.success(request, "Your contact have been saved!")
    return render(request,'contact.html')





    



