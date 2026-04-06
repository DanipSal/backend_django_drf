from django.urls import path
from .views import UserView, RoleView # Importamos las vistas que ya tenés listas

urlpatterns = [
    path('users/', UserView.as_view()), # Ruta para ver la lista de usuarios 
    path('roles/', RoleView.as_view()), # Ruta para ver la lista de roles 
]