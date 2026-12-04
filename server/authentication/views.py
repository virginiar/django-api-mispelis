from django.contrib.auth import authenticate, login, logout
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import UserSerializer

# Create your views here.
class LoginView(APIView):
    """Vista de login de un usuario"""

    def post(self, request):
        # Recuperando las credenciales y autenticando al usuario
        email = request.data.get('email', None)
        password = request.data.get('password', None)
        user = authenticate(email=email, password=password)

        if user:
            # Añadiendo a la request la informacióń de sesión
            login(request, user)
            return Response(
                UserSerializer(user).data,
                status=status.HTTP_200_OK)
        # Si el usuario no es válido, se devuelve un error
        return Response(status=status.HTTP_404_NOT_FOUND)


class LogoutView(APIView):
    """Vista de logout de un usuario"""

    def post(self, request):
        # Borrando la información de sesión
        logout(request)
        # Devolviendo la respuesta al cliente
        return Response(status=status.HTTP_200_OK)


class SignupView(generics.CreateAPIView):
    """Vista de registro de un usuario"""

    serializer_class = UserSerializer
