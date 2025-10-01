"""
Django settings for example_project.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-example-key-change-in-production"

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Django GovBR Theme
    "django_govbr_theme",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "example_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # GovBR Context Processors
                "django_govbr_theme.context_processors.govbr_context",
                "django_govbr_theme.context_processors.govbr_menu",
            ],
        },
    },
]

WSGI_APPLICATION = "example_project.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ===================================
# Configurações GovBR Theme
# ===================================

GOVBR_PORTAL_NAME = "Portal de Exemplo"
GOVBR_SHOW_SEARCH = True

# Layout: False = Largura Fixa (container-lg), True = Largura Fluida (container-fluid)
# GOVBR_LAYOUT_FLUID = True  # Padrão: False (largura fixa com menu flutuante)

LOGIN_URL = "/admin/login/"
LOGOUT_URL = "/admin/logout/"

GOVBR_MENU_ITEMS = [
    {"label": "Início", "url": "/", "icon": "fas fa-home"},
    {
        "label": "Sobre",
        "url": "#",
        "icon": "fas fa-info-circle",
        "children": [
            {"label": "Equipe", "url": "/sobre/equipe/"},
            {"label": "História", "url": "/sobre/historia/"},
        ],
    },
    {
        "label": "Serviços",
        "url": "#",
        "icon": "fas fa-cogs",
        "children": [
            {"label": "Consulta de Processos", "url": "/servicos/consulta/"},
        ],
    },
    {
        "label": "Administração",
        "url": "#",
        "icon": "fas fa-shield-alt",
        "children": [
            {"label": "Usuários", "url": "/admin/auth/user/"},
            {"label": "Grupos", "url": "/admin/auth/group/"},
        ],
    },
]

# Redes Sociais
GOVBR_SOCIAL_LINKS = {
    "facebook": "https://facebook.com",
    "twitter": "https://twitter.com",
    "instagram": "https://instagram.com",
    "linkedin": "https://linkedin.com",
    "youtube": "https://youtube.com",
    "whatsapp": "https://wa.me/5500000000000",
    "rss": "/rss/",
}

# Footer do Menu
GOVBR_MENU_FOOTER_LOGOS = [
    "/static/img/logo1.png",
    "/static/img/logo2.png",
]

GOVBR_MENU_FOOTER_LINKS = [
    {"label": "Link externo 1", "url": "https://exemplo.gov.br"},
    {"label": "Link externo 2", "url": "https://exemplo2.gov.br"},
]

GOVBR_MENU_FOOTER_INFO = "Todo o conteúdo deste site está publicado sob a licença <strong>Creative Commons Atribuição-SemDerivações 3.0</strong>"

# Footer Principal (com múltiplas colunas)
GOVBR_FOOTER_LINKS = [
    {
        "title": "Assuntos",
        "links": [
            {"label": "Link 1", "url": "/assunto-1/"},
            {"label": "Link 2", "url": "/assunto-2/"},
            {"label": "Link 3", "url": "/assunto-3/"},
        ],
    },
    {
        "title": "Serviços",
        "links": [
            {"label": "Serviço 1", "url": "/servico-1/", "target": "_blank"},
            {"label": "Serviço 2", "url": "/servico-2/", "target": "_blank"},
            {"label": "Serviço 3", "url": "/servico-3/", "target": "_blank"},
        ],
    },
    {
        "title": "Notícias",
        "links": [
            {"label": "Últimas notícias", "url": "/noticias/"},
            {"label": "Destaques", "url": "/noticias/destaques/"},
        ],
    },
    {
        "title": "Navegação",
        "links": [
            {"label": "Mapa do site", "url": "/mapa-do-site/"},
            {"label": "Acessibilidade", "url": "/acessibilidade/"},
        ],
    },
]

GOVBR_FOOTER_INFO = 'Portal de Exemplo | Desenvolvimento: <a href="https://exemplo.gov.br" target="_blank">Órgão</a>'

# URLs para Avatar
GOVBR_PROFILE_URL = "/admin/"  # Por enquanto, redireciona para admin
GOVBR_SETTINGS_URL = None  # Não implementado ainda
LOGIN_URL = "/login/"
LOGOUT_URL = "/logout/"

# Redirecionamento após login
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"
