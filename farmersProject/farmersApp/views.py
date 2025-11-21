from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from .forms import SignupForm, LoginForm, FarmerFrom, SendSmsForm
from .models import Farmer, SmsLog
from django.db.models import Count 
from django.core.exceptions import ObjectDoesNotExist
from django.contrib import messages

def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            try:
                User.object.create_user(
                    username = form.cleaned_data['username'],
                    email = form.cleaned_data['email'],
                    password = form.cleaned_data['password']
                )
                messages.success(request, "Signup successful. Please log in.")
                return redirect('farmersApp:login')
            except:
                messages.error(request, "An error occurred during signup. Please try again.")
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form}) 

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            user = authenticate(request, email=email, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('farmersApp:stats')
            else:
                # Generic error for security
                messages.error(request, "Invalid email or password.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})
