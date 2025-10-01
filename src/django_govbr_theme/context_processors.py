"""Context processors para Django GovBR Theme."""

from django.conf import settings


def govbr_context(request):
    """
    Adiciona variáveis do GovBR ao contexto dos templates.

    Adicione ao settings.py:
        TEMPLATES = [{
            'OPTIONS': {
                'context_processors': [
                    ...
                    'django_govbr_theme.context_processors.govbr_context',
                ],
            },
        }]
    """
    # Define a classe do container baseado na configuração de layout
    layout_fluid = getattr(settings, "GOVBR_LAYOUT_FLUID", False)
    container_class = "container-fluid" if layout_fluid else "container-lg"

    return {
        "GOVBR_PORTAL_NAME": getattr(settings, "GOVBR_PORTAL_NAME", "Portal GovBR"),
        "GOVBR_LOGO_URL": getattr(settings, "GOVBR_LOGO_URL", None),
        "GOVBR_SHOW_SEARCH": getattr(settings, "GOVBR_SHOW_SEARCH", True),
        "GOVBR_SOCIAL_LINKS": getattr(settings, "GOVBR_SOCIAL_LINKS", {}),
        "GOVBR_MENU_FOOTER_LOGOS": getattr(settings, "GOVBR_MENU_FOOTER_LOGOS", []),
        "GOVBR_MENU_FOOTER_LINKS": getattr(settings, "GOVBR_MENU_FOOTER_LINKS", []),
        "GOVBR_MENU_FOOTER_INFO": getattr(
            settings,
            "GOVBR_MENU_FOOTER_INFO",
            "Todo o conteúdo deste site está publicado sob a licença <strong>Creative Commons Atribuição-SemDerivações 3.0</strong>",
        ),
        "GOVBR_FOOTER_INFO": getattr(settings, "GOVBR_FOOTER_INFO", None),
        "GOVBR_FOOTER_LINKS": getattr(settings, "GOVBR_FOOTER_LINKS", []),
        "GOVBR_PROFILE_URL": getattr(settings, "GOVBR_PROFILE_URL", None),
        "GOVBR_SETTINGS_URL": getattr(settings, "GOVBR_SETTINGS_URL", None),
        "LOGIN_URL": getattr(settings, "LOGIN_URL", "/login/"),
        "LOGOUT_URL": getattr(settings, "LOGOUT_URL", "/logout/"),
        "GOVBR_LAYOUT_FLUID": layout_fluid,
        "GOVBR_CONTAINER_CLASS": container_class,
    }


def govbr_menu(request):
    """
    Adiciona itens de menu ao contexto.

    Configure no settings.py:
        GOVBR_MENU_ITEMS = [
            {'label': 'Início', 'url': '/', 'icon': 'fas fa-home'},
            {'label': 'Sobre', 'url': '/sobre/', 'icon': 'fas fa-info-circle'},
        ]
    """
    menu_items = getattr(settings, "GOVBR_MENU_ITEMS", [])

    # Marcar item ativo baseado na URL atual
    current_path = request.path
    for item in menu_items:
        item["is_active"] = item.get("url") == current_path
        if "children" in item:
            for child in item["children"]:
                child["is_active"] = child.get("url") == current_path

    return {
        "menu_items": menu_items,
    }
