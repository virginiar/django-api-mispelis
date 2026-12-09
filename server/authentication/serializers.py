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

    def validate_password(self, value):
        """Encriptando la contraseña"""
        return make_password(value)

    def validate_username(self, value):
        """Validando que el nombre de usuario sea único"""
        # Eliminando espacios
        value = value.replace(" ", "")
        try:
            user = get_user_model().objects.get(username=value)
            # Permitir enviar el nombre de usuario actual
            if user == self.instance:
                return value
        except get_user_model().DoesNotExist:
            return value
        raise serializers.ValidationError("Nombre de usuario en uso")

    def validate_email(self, value):
        """Validando que el email sea único"""
        # Comprobar si ya existe un usuario registrado con ese email
        try:
            get_user_model().objects.get(email=value)
        except get_user_model().DoesNotExist:
            return value
        # En cualquier otro caso la validación fallará
        raise serializers.ValidationError("Email en uso")

    # Evitando que se pueda editar el email
    def update(self, instance, validated_data):
        # Previniendo el borrado
        validated_data.pop('email', None)
        # Continuando la ejecución
        return super().update(instance, validated_data)
