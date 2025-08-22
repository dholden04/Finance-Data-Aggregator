from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
# Create your models here.
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    preferred_currency = models.CharField(max_length=5, default="USD")
    is_premium = models.BooleanField(default=False)
    profile_created = models.DateTimeField(default=timezone.now)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email

