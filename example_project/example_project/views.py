"""Views customizadas para o example_project."""

from django.contrib import messages
from django.contrib.auth import views as auth_views
from django.shortcuts import render


class CustomLoginView(auth_views.LoginView):
    """LoginView customizada com mensagem de sucesso."""

    template_name = "login.html"

    def form_valid(self, form):
        """Adiciona mensagem de sucesso ao fazer login."""
        messages.success(self.request, f"Bem-vindo(a), {form.get_user().get_short_name() or form.get_user().username}!")
        return super().form_valid(form)


class CustomLogoutView(auth_views.LogoutView):
    """LogoutView customizada com mensagem de sucesso."""

    next_page = "/"

    def dispatch(self, request, *args, **kwargs):
        """Adiciona mensagem de sucesso ao fazer logout."""
        if request.user.is_authenticated:
            messages.info(request, "Você saiu da sua conta com sucesso.")
        return super().dispatch(request, *args, **kwargs)


def sobre_view(request):
    """Página Sobre."""
    breadcrumb_items = [
        {"label": "Página inicial", "url": "/", "is_home": True},
        {"label": "Sobre", "is_active": True},
    ]
    return render(request, "sobre.html", {"breadcrumb_items": breadcrumb_items})


def sobre_equipe_view(request):
    """Página Sobre > Equipe."""
    breadcrumb_items = [
        {"label": "Página inicial", "url": "/", "is_home": True},
        {"label": "Sobre", "url": "/sobre/"},
        {"label": "Equipe", "is_active": True},
    ]
    return render(request, "sobre_equipe.html", {"breadcrumb_items": breadcrumb_items})


def sobre_historia_view(request):
    """Página Sobre > História."""
    breadcrumb_items = [
        {"label": "Página inicial", "url": "/", "is_home": True},
        {"label": "Sobre", "url": "/sobre/"},
        {"label": "História", "is_active": True},
    ]
    return render(request, "sobre_historia.html", {"breadcrumb_items": breadcrumb_items})


def servicos_view(request):
    """Página Serviços."""
    breadcrumb_items = [
        {"label": "Página inicial", "url": "/", "is_home": True},
        {"label": "Serviços", "is_active": True},
    ]
    return render(request, "servicos.html", {"breadcrumb_items": breadcrumb_items})


def servicos_consulta_view(request):
    """Página Serviços > Consulta."""
    breadcrumb_items = [
        {"label": "Página inicial", "url": "/", "is_home": True},
        {"label": "Serviços", "url": "/servicos/"},
        {"label": "Consulta de Processos", "is_active": True},
    ]
    return render(request, "servicos_consulta.html", {"breadcrumb_items": breadcrumb_items})
