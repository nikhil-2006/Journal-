from django.db import models

def Model(models.Model):
    name = models.CharField(max_length = 50)
    email = models.EmailField(unique = TRUE)
    password = models.CharField(max_length = 50)