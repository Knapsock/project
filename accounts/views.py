from django.shortcuts import render
from django.http import HttpResponse

def login_view(request):
    return HttpResponse("This is the login page")

def signup_view(request):
    return HttpResponse("This is the signup page")

def logout_view(request):
    return HttpResponse("You have been logged out")
