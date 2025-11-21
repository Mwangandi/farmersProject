from django.contrib import admin
from .models import Farmer, SmsLog

# Register your models here.
admin.site.register(Farmer)
admin.site.register(SmsLog)