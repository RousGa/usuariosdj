from django import forms
from django.contrib.auth import authenticate

from .models import User


class UserRegisterForm(forms.ModelForm):
    
    #Agregando campos que no estan en el modelo(password1 y password2)
    password1 = forms.CharField(
        label='Contraseña',
        required=True,
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Contraseña'
            }
        )
    )
    
    password2 = forms.CharField(
            label='Contraseña',
            required=True,
            widget=forms.PasswordInput(
                attrs={
                    'placeholder': 'Repetir contraseña'
                }
            )
        )
    
    class Meta:
        
        model = User 
        fields = (
            'username',
            'email',
            'nombres',
            'apellidos',
            'genero',
        )
    
    #Validando que password1 y password2 coincidan
    def clean_password2(self): #tomamos password2
        if self.cleaned_data['password1'] != self.cleaned_data['password2']: #Si son diferentes
            self.add_error('password2', 'Las contraseñas no coinciden') #Envia una notificacion en el campo password2
            
            
            
            
            
class LoginForm(forms.Form):
    username = forms.CharField(
        label='Username',
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Username',
                'style':'{ margin: 10px }'
            }
        )
    )
    password = forms.CharField(
            label='Contraseña',
            required=True,
            widget=forms.PasswordInput(
                attrs={
                    'placeholder': 'Contraseña'
                }
            )
        )
    
    def clean(self):
        self.cleaned_data = super(LoginForm, self).clean() #Sobreescribiendo el metodo
        username = self.cleaned_data['username']
        password = self.cleaned_data['password']
        
        #si no son correctos las credenciales y no se ha creado el user de sesion
        if not authenticate(username=username, password=password):
            #Datos incorrectos, lanza el sig. error
            raise forms.ValidationError('Los datos de usuario, no son correctos')
        
        return self.cleaned_data #Retorna el lo de siempre
    
    
class UpdatePasswordForm(forms.Form):
    password1 = forms.CharField(
        label='Contraseña',
        required=True,
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Contraseña actual'
            }
        )
    )
    
    password2 = forms.CharField(
            label='Contraseña',
            required=True,
            widget=forms.PasswordInput(
                attrs={
                    'placeholder': 'Contraseña Nueva'
                }
            )
        )
    

class VerificacionForm(forms.Form):
    codregistro = forms.CharField(required=True)
    
    def __init__(self, pk, *args, **kwargs):
        self.id_user = pk
        super(VerificacionForm, self).__init__(*args, **kwargs)
    
    
    def clean_codregistro(self):
        codigo = self.cleaned_data['codregistro']
        
        if len(codigo) == 6:
            #Verificamos si el codigo y el id del usuario son validos
            activo = User.objects.cod_validation(
                self.id_user,
                codigo
            )
            if not activo:
                raise forms.ValidationError('El codigo es incorrecto...')
        else:
            raise forms.ValidationError('El codigo es incorrecto...')
            