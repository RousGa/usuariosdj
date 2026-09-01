import datetime

from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy, reverse

from django.views.generic import(
    TemplateView
)

# Create your views here.

class FechaMixin(object):
    
    def get_context_data(self, **kwargs):
        context = super(FechaMixin, self).get_context_data(**kwargs)
        context["fecha"] = datetime.datetime.now()
        return context

class TemplatePruebaMixin(FechaMixin, TemplateView):
    template_name = "home/mixin.html"

#hace que no puedan acceder a una url si no estan logueado
class HomePage(LoginRequiredMixin, TemplateView):
    template_name = "home/index.html"
    #si acceden a una url sin estar logueados, mandalos al url de inicio de sesion
    login_url = reverse_lazy('users_app:user-login') 
    


