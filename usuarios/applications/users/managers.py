from django.db import models
from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager, models.Manager):
    
    #_ metodo de uso interno
    def _create_user(self, username, email, password, is_staff, is_superuser, is_active, **extra_fields):
        user = self.model(
            username = username,
            email=email,
            is_staff = is_staff, 
            is_superuser = is_superuser,
            is_active=is_active,
            **extra_fields
        )
        user.set_password(password) #Ya lo trae django, hace que se encripte el password
        user.save(using=self._db)# using hace referencia a que base de datos vamos a trabajar
        return user
    
    
    def create_user(self, username, email, password=None, **extra_fields):
        return self._create_user(username, email, password, False, False, False, **extra_fields)
    
    
    
    def create_superuser(self, username, email, password=None, **extra_fields):
        return self._create_user(username, email, password, True, True, True, **extra_fields) #que solo se llame la funcion desde la terminal o dentro de la clase
    
    
    def cod_validation(self, id_user, cod_registro):
        #Si es correcto y tambien existe
        if self.filter(id=id_user, codregistro=cod_registro).exists():
            return True
        else:
            return False
        
    
    