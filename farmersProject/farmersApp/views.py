from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from .forms import SignupForm, LoginForm, FarmerForm, SendSmsForm
from .models import Farmer, SmsLog
from django.db.models import Count 
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            try:
                User.objects.create_user(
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
            username = form.cleaned_data['username']  # use username
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('farmersApp:dashboard')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

# @login_required
def logout_view(request):
    auth_logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('farmersApp:login')

from django.contrib.auth.hashers import check_password 
from .forms import FarmerLoginForm
def farmer_login(request):
    # Don't log out automatically
    # logout_view(request)

    if request.method == 'POST':
        form = FarmerLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                farmer = Farmer.objects.get(email=email)
            except Farmer.DoesNotExist:
                messages.error(request, "Invalid email or password")
                return redirect('farmersApp:farmer_login')
            
            if farmer.email == email:
                request.session['farmer_id'] = farmer.id
                messages.success(request, f"Welcome {farmer.first_name}!")
                return redirect('farmersApp:dashboard')

            # # Check password (hashed)
            # if check_password(password, farmer.password):
            #     # Log in by setting session
            #     request.session['farmer_id'] = farmer.id
            #     messages.success(request, f"Welcome {farmer.first_name}!")
            #     return redirect('farmersApp:dashboard')
            # else:
            #     messages.error(request, "Invalid email or password")
            #     return redirect('farmersApp:farmer_login')
    else:
        form = FarmerLoginForm()

    return render(request, 'farmer_login.html', {'form': form})

def farmer_logout(request):
    request.session.flush()  # clears session
    messages.success(request, "Logged out successfully")
    return redirect('farmersApp:farmer_login')


@login_required
def farmers(request):
    farmers = Farmer.objects.all()
    return render(request, 'farmers.html', {'farmers': farmers})

@login_required
def register_farmer(request):
    if request.method == 'POST':
        form = FarmerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Farmer registered successfully.")
            return redirect('farmersApp:farmers')
    else:
        form = FarmerForm()
    return render(request, 'register_farmer.html', {'form': form})


from .send_sms import send_sms as send_custom_sms
from .forms import SendSmsForm
def sendsms_view(request, farmer_id):
    farmer = get_object_or_404(Farmer, id=farmer_id)
    
    if request.method == 'POST':
        form = SendSmsForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data['message']
            ok, resp = send_custom_sms(farmer.phone, message)

        if ok:
            SmsLog.objects.create(farmer=farmer, number=farmer.phone, message=message)
            messages.success(request, f"SMS sent to {farmer.first_name} {farmer.last_name}")
            return redirect('farmersApp:farmers')
            messages.error(request, resp)
    else:
        form = SendSmsForm()

    context = {'form':form, 'farmer':farmer}
    return render(request, 'send_sms.html', context)

from django.contrib.auth.models import User
# @login_required
def dashboard(request):
    farmer_count = Farmer.objects.count()
    user_list = User.objects.all()
    sms_count = SmsLog.objects.count()
    farmer_list = Farmer.objects.all()
    user_count = User.objects.count()
    
    farmer_id = request.session.get('farmer_id')
    if farmer_id:
        farmer = Farmer.objects.get(id=farmer_id)
    else:
        farmer = None
        
    return render(request, 'dashboard.html', {
        'farmer_count': farmer_count,
        'sms_count': sms_count,
        'user_count': user_count,
        'user_list': user_list,
        'farmers': farmer_list,
        'farmer': farmer
    })
