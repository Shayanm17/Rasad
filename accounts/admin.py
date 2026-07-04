# accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'phone_number', 'is_teacher', 'is_viceprincipal', 'is_principal', 'is_superadmin']
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('phone_number', 'is_teacher', 'is_viceprincipal', 'is_principal', 'is_superadmin')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('phone_number', 'is_teacher', 'is_viceprincipal', 'is_principal', 'is_superadmin')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)