from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group

# Register your models here.
# Permite gestionar los usuarios al administrador
@admin.register(get_user_model())
class CustomUserAdmin(UserAdmin):
    pass

# Desactivando los grupos de usuarios
admin.site.unregister(Group)
