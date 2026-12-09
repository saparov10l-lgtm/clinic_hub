from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, SMSVerification


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('id', 'email', 'is_staff', 'is_active')
    ordering = ('id',)


@admin.register(SMSVerification)
class SMSVerificationAdmin(admin.ModelAdmin):
    list_display = ('id',)