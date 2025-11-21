from django.urls import path
from . import views
from django.views.generic import RedirectView

app_name = "farmersApp"
# {url 'farmersApp:'}
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='login/')),  # <- change here
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view , name="login"),
    path("farmer-login/", views.farmer_login , name="farmer_login"),
    path("logout/", views.logout_view, name="logout"),
    path("farmer-logout/", views.farmer_logout, name="farmer_logout"),
    path("register-farmer/", views.register_farmer, name="register_farmer"),
    path("farmers/", views.farmers, name="farmers"),
    path("send-sms/<int:farmer_id>/", views.sendsms_view, name="send_sms"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
