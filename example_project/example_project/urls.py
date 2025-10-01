"""
URL configuration for example_project project.
"""

from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

from .views import (
    CustomLoginView,
    CustomLogoutView,
    servicos_consulta_view,
    servicos_view,
    sobre_equipe_view,
    sobre_historia_view,
    sobre_view,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", TemplateView.as_view(template_name="example.html"), name="home"),
    # Páginas de conteúdo (com breadcrumb)
    path("sobre/", sobre_view, name="sobre"),
    path("sobre/equipe/", sobre_equipe_view, name="sobre_equipe"),
    path("sobre/historia/", sobre_historia_view, name="sobre_historia"),
    path("servicos/", servicos_view, name="servicos"),
    path("servicos/consulta/", servicos_consulta_view, name="servicos_consulta"),
    # Autenticação (com mensagens de sucesso)
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),
]
