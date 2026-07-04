# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    """
    Custom User model for the school management system
    """
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_teacher = models.BooleanField(default=False)
    is_viceprincipal = models.BooleanField(default=False)
    is_principal = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'