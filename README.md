# Proyecto REST API en Django
Proyecto para practicar Django creando una REST API para un portal de películas con Django REST Framework.
Basado en el curso [Curso Práctico de Django: Desarrollo Web Backend con Python](udemy.com/course/curso-django-2-practico-desarrollo-web-python-3/).

La gestión de contraseñas se realiza con [django-rest-passwordreset](https://pypi.org/project/django-rest-passwordreset).

Sistemas desarrollados:
- Sistema de autenticación
- Sistema de películas
- Sistema de búsqueda
- Sistema de perfiles de usuario
- Sistema de películas de usuario

## Instalación con Pipenv
- Instalación de paquetes
```bash
pipenv install django pylint pylint-django pylint-celery
pipenv install djangorestframework
pipenv install django-rest-passwordreset
pipenv install django-cors-headers
pipenv install Pillow
pipenv install django-filter
```

- Creación del proyecto
```bash
pipenv run django-admin startproject server
```

## Ejecución del proyecto
- Ejecución directa
```bash
pipenv run python server/manage.py runserver
```

- Añadiendo script en Pipfile
```bash
[scripts]
server          = "python manage.py runserver"
migrate         = "python manage.py migrate"
startapp        = "python manage.py startapp"
makemigrations  = "python manage.py makemigrations"
createsuperuser = "python manage.py createsuperuser"
```

La ejecución se realiza con:
```bash
pipenv run server
```


