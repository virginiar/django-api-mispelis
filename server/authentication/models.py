from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
def path_to_avatar(instance, filename):
    return f'avatars/{instance.id}/{filename}'

class CustomUser(AbstractUser):
    email = models.EmailField(
        max_length=150, unique=True)
    avatar = models.ImageField(
        upload_to=path_to_avatar, null=True, blank=True)
    # Declarando email como identificador del usuario
    USERNAME_FIELD = 'email'
    # Declarando los campor requeridos para un usuario
    REQUIRED_FIELDS = ['username', 'password']
