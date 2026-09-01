from django.core.mail import send_mail #Tambien puedes usar sendgrid
from django.urls import reverse_lazy, reverse
from django.contrib.auth import authenticate, login, logout #Funcion para autenticarse, para login, para cerrar sesion
from django.http import HttpResponseRedirect
from django.contrib.auth.mixins import LoginRequiredMixin

from django.views.generic import(
    View, CreateView
)
from django.views.generic.edit import(
    FormView
)

from .forms import UserRegisterForm, LoginForm, UpdatePasswordForm, VerificacionForm
from .models import User
from .functions import code_generator


# Create your views here.

#La contrasena no se mandan en textos planos
# class UserRegisterView(CreateView):
#     template_name = 'users/register.html'
#     form_class = UserRegisterForm
#     success_url = '/'

#Registrando usuario
class UserRegisterView(FormView):
    template_name = 'users/register.html'
    form_class = UserRegisterForm
    success_url = '/'
    
    def form_valid(self, form):
        
        #Generamos el codigo
        codigo = code_generator()
        
        #
        usuario = User.objects.create_user(
            form.cleaned_data['username'],
            form.cleaned_data['email'],
            form.cleaned_data['password1'],
            nombres=form.cleaned_data['nombres'],
            apellidos=form.cleaned_data['apellidos'],
            genero=form.cleaned_data['genero'],
            codregistro=codigo
        )
        #
        #enviar el codigo al email del user
        asunto = 'Confirmacion de email'
        mensaje = 'Codigo de verificacion: ' + codigo
        email_remitente = 'rousg3041@gmail.com'
        
        send_mail(asunto, mensaje, email_remitente, [form.cleaned_data['email'],])
        
        #Redirigir a pantalla de validacion
        return HttpResponseRedirect(
            reverse(
                'users_app:user-verification',
                kwargs={'pk':usuario.id}
            )
        )
        
        
        # return super(UserRegisterView, self).form_valid(form)
    




#El usuario hace el login
class LoginUser(FormView):
    template_name = 'users/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('home_app:panel')
    
    def form_valid(self, form):
        #
        user = authenticate( #"¿Quién eres y tus credenciales son correctas?"
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password']
        )
        
        login(self.request, user) #"Ya comprobé quién eres. Ahora voy a mantenerte identificado mediante la sesión."
        #
        return super(LoginUser, self).form_valid(form)


#Cerrando sesion
#View solamente ejecuta algo
class LogoutView(View):
    
    def get(self, request, *args, **kargs):
        logout(request)
        
        return HttpResponseRedirect(
            reverse(
                'users_app:user-login'
            )
        )
        
        
#Actualizar password
class UpdatePasswordView(LoginRequiredMixin, FormView):
    template_name = 'users/update.html'
    form_class = UpdatePasswordForm
    success_url = reverse_lazy('users_app:user-login')
    #si acceden a una url sin estar logueados, mandalos al url de inicio de sesion
    login_url = reverse_lazy('users_app:user-login') 
        
    def form_valid(self, form):
        #
        usuario = self.request.user #Recuperando user activo
        #Revisar si este usuario y password son correctos y estan en la BD
        user = authenticate(
            username=usuario.username,
            password=form.cleaned_data['password1']
        )
        
        if user: #Si existe el user
            new_password = form.cleaned_data['password2'] #Recupera el nuevo password en el form
            usuario.set_password(new_password) #Hashea el new password
            usuario.save()
            
        logout(self.request)#Cerrar sesion para que se loguee con el nuevo password
        #
        return super(UpdatePasswordView, self).form_valid(form)
    
    
class CodeVerificationView(FormView):
    template_name = 'users/verification.html'
    form_class = VerificacionForm
    success_url = reverse_lazy('users_app:user-login')
    
    def get_form_kwargs(self):
        kwargs = super(CodeVerificationView, self).get_form_kwargs()
        kwargs.update({
            'pk': self.kwargs['pk']
        })
        
        return kwargs
    
    def form_valid(self, form):
        #
        User.objects.filter( #Si en vez de filter usamos get, recuperamos todo el objetto. pero no tendriamos la funcion filter
            id=self.kwargs['pk']  
        ).update(
            is_active=True
        )
        
        return super(CodeVerificationView, self).form_valid(form)