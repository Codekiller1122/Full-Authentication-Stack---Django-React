from django.db import models
from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    # Extend later: phone number, 2FA flags, etc.
    phone_number = models.CharField(max_length=30, blank=True, null=True)
    is_phone_verified = models.BooleanField(default=False)
