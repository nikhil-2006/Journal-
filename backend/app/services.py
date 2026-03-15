from django.contrib.auth.heshers import make_password
from .models import User

def createUser(data):
    return User.objects.create(
        name = data['name'],
        email = data['email'],
        password = make_password(data['password'])
    )