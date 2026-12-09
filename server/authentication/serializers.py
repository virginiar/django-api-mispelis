from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)
    password = serializers.CharField(
        min_length=8,
        write_only=True)
    avatar = serializers.ImageField(
        required=False, allow_null=True)

    class Meta:
        model = get_user_model()
        fields = ('email', 'username', 'password', 'avatar')

    # Encriptando la contraseña
    def validate_password(self, value):
        return make_password(value)
    