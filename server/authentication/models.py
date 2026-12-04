from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class CustomUser(AbstractUser):
    email = models.EmailField(max_length=150, unique=True)
    # Declarando email como identificador del usuario
    USERNAME_FIELD = 'email'
    # Declarando los campor requeridos para un usuario
    REQUIRED_FIELDS = ['username', 'password']
