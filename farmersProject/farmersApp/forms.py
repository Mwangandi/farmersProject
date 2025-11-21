from django import forms
from django.contrib.auth.models import User
from .models import Farmer, SmsLog

# Signup Form
class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 
                  'email', 
                  'password']
        
class FarmerFrom(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = ['name', 'email', 'phone']

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    
        
    
class SendSmsForm(forms.ModelForm):
    class Meta:
        model = SmsLog
        fields = ['number', 'message']