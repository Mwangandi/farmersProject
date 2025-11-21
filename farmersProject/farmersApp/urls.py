from django.urls import path
from . import views

app_name = "farmersApp"
# {url 'farmersApp:'}

urlpatterns = [
    path("api/signup", views.signup, name="signup"),
    path("api/login", views.login, name="login"),
    path("api/register-farmer", views.register_farmer, name="register_farmer"),
    path("api/stats", views.stats, name="stats"),
    path("api/farmers", views.farmers, name="farmers"),
    path("api/send-sms", views.send_sms_view, name="send_sms"),
]