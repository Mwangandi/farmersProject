from django import forms
from django.contrib.auth.models import User
from .models import Farmer, SmsLog

INPUT_STYLE = {'class': 'form-control', 'style': 'width:400px;'}

# Signup Form
class SignupForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs=INPUT_STYLE))
    first_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs=INPUT_STYLE))
    last_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs=INPUT_STYLE))
    email = forms.EmailField(widget=forms.EmailInput(attrs=INPUT_STYLE))
    phone = forms.CharField(max_length=15, widget=forms.TextInput(attrs=INPUT_STYLE))
    password = forms.CharField(widget=forms.PasswordInput(attrs=INPUT_STYLE))


class FarmerForm(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = ['first_name','last_name', 'email', 'phone','password']
        widgets = {
            'password': forms.PasswordInput(attrs={'class': 'form-control', 'style':'width:400px;'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'style':'width:400px;'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'style':'width:400px;'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'style':'width:400px;'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'style':'width:400px;'}),
        }

from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs=INPUT_STYLE))
    password = forms.CharField(widget=forms.PasswordInput(attrs=INPUT_STYLE))
    
class FarmerLoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs=INPUT_STYLE))
    password = forms.CharField(widget=forms.PasswordInput(attrs=INPUT_STYLE))
    

class SendSmsForm(forms.ModelForm):
    class Meta:
        model = SmsLog
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'class': 'form-control', 'style': 'width:400px; height:100px;'})
        }