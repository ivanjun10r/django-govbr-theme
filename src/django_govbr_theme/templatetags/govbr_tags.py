"""Template tags para componentes GovBR Design System."""

from django import template
from django.conf import settings

register = template.Library()


@register.inclusion_tag("govbr/components/header.html", takes_context=True)
def govbr_header(context, title=None, logo_url=None, show_search=True):
    """
    Renderiza o header do GovBR DS.

    Uso:
        {% govbr_header title="Meu Portal" show_search=True %}
    """
    return {
        "title": title or getattr(settings, "GOVBR_PORTAL_NAME", "Portal GovBR"),
        "logo_url": logo_url or getattr(settings, "GOVBR_LOGO_URL", None),
        "show_search": show_search,
        "user": context.get("user"),
        "request": context.get("request"),
        "GOVBR_CONTAINER_CLASS": context.get("GOVBR_CONTAINER_CLASS", "container-lg"),
    }


@register.inclusion_tag("govbr/components/menu.html", takes_context=True)
def govbr_menu(context, menu_items=None):
    """
    Renderiza o menu de navegação do GovBR DS.

    Uso:
        {% govbr_menu menu_items=menu_items %}
    """
    return {
        "menu_items": menu_items or context.get("menu_items", []),
        "request": context.get("request"),
        "GOVBR_PORTAL_NAME": context.get("GOVBR_PORTAL_NAME", "Portal GovBR"),
        "GOVBR_LOGO_URL": context.get("GOVBR_LOGO_URL"),
        "GOVBR_SOCIAL_LINKS": context.get("GOVBR_SOCIAL_LINKS", {}),
        "GOVBR_MENU_FOOTER_LOGOS": context.get("GOVBR_MENU_FOOTER_LOGOS", []),
        "GOVBR_MENU_FOOTER_LINKS": context.get("GOVBR_MENU_FOOTER_LINKS", []),
        "GOVBR_MENU_FOOTER_INFO": context.get("GOVBR_MENU_FOOTER_INFO", ""),
    }


@register.inclusion_tag("govbr/components/footer.html", takes_context=True)
def govbr_footer(context, show_social=True):
    """
    Renderiza o footer do GovBR DS.

    Uso:
        {% govbr_footer show_social=True %}
    """
    return {
        "GOVBR_PORTAL_NAME": context.get("GOVBR_PORTAL_NAME", getattr(settings, "GOVBR_PORTAL_NAME", "Portal GovBR")),
        "GOVBR_FOOTER_LINKS": context.get("GOVBR_FOOTER_LINKS", []),
        "GOVBR_SOCIAL_LINKS": context.get("GOVBR_SOCIAL_LINKS", {}),
        "GOVBR_FOOTER_INFO": context.get("GOVBR_FOOTER_INFO"),
        "show_social": show_social,
        "GOVBR_CONTAINER_CLASS": context.get("GOVBR_CONTAINER_CLASS", "container-lg"),
    }


@register.inclusion_tag("govbr/components/avatar.html", takes_context=True)
def govbr_avatar(context):
    """
    Renderiza o avatar/login do usuário.

    Uso:
        {% govbr_avatar %}
    """
    user = context.get("user")
    return {
        "user": user,
        "is_authenticated": user and user.is_authenticated,
        "LOGIN_URL": context.get("LOGIN_URL", "/login/"),
        "LOGOUT_URL": context.get("LOGOUT_URL", "/logout/"),
        "GOVBR_PROFILE_URL": context.get("GOVBR_PROFILE_URL"),
        "GOVBR_SETTINGS_URL": context.get("GOVBR_SETTINGS_URL"),
        "request": context.get("request"),
    }


@register.inclusion_tag("govbr/components/breadcrumb.html", takes_context=True)
def govbr_breadcrumb(context, items=None):
    """
    Renderiza breadcrumb do GovBR DS.

    Uso:
        {% govbr_breadcrumb items=breadcrumb_items %}
    """
    return {
        "items": items or context.get("breadcrumb_items", []),
    }
