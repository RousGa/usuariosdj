from django.db import models

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin

from .managers import UserManager
# Create your models here.
#PermissionsMixin: Para tener el control del modelo usuario y usar el modelo que hemos creado y no el default

class User(AbstractBaseUser, PermissionsMixin):
    
    GENDER_CHOICES = (
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otros'),
    )
    
    username = models.CharField(max_length=10, unique=True)
    email = models.EmailField()
    nombres = models.CharField(max_length=30, blank=True)
    apellidos = models.CharField(max_length=30, blank=True)
    genero = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    codregistro = models.CharField(max_length=6, blank=True) #codigo de registro que se enviara por email

    is_staff = models.BooleanField(default=False) #Puede o no acceder al administrador
    is_active = models.BooleanField(default=False) #Lo trae AbstractBaseUser


    USERNAME_FIELD = 'username' #Como el modelo original lo pide, se especifica cual sera el usernamefield
    REQUIRED_FIELDS = ["email"] #Que ademas pida el email, ya que se definio en el manager
    
    objects = UserManager()

    def get_shor_name(self):
        return self.username
    
    def get_full_name(self):
        return self.nombres + ' ' + self.apellidos