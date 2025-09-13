

Paso 01: Crear un entorno virtual

`python -m venv env`

Paso 02: Activar el entorno virtual

`.\env\Scripts\activate`

Paso 03: Instalar las dependencias
``pip install django``
`pip install djangorestframework`


Paso 04: Crear un proyecto de Django
`django-admin startproject myproject`

Paso 05: Crear una aplicación dentro del proyecto
```py manage.py startapp myapp```


.....
EJECUTAR MIGRACIONES
`python manage.py makemigrations`
`python manage.py migrate`

## Crear serializers
Crear un archivo serializers.py en la carpeta de la app y definir los serializers para los modelos.


