# Compatibilidade

## Versões Suportadas

### Python
- 3.10, 3.11, 3.12, 3.13

### Django
- 4.2 LTS (suporte até Abril 2026)
- 5.0 (suporte até Abril 2025)
- 5.1 (versão atual)

## Matriz de Compatibilidade

| Python | Django 4.2 | Django 5.0 | Django 5.1 |
|--------|-----------|-----------|-----------|
| 3.10 | ✅ | ✅ | ✅ |
| 3.11 | ✅ | ✅ | ✅ |
| 3.12 | ✅ | ✅ | ✅ |
| 3.13 | ✅ | ✅ | ✅ |

## Instalação

```bash
# Django 4.2 LTS (recomendado para produção)
pip install django-govbr-theme "django>=4.2,<5.0"

# Django 5.1 (mais recente)
pip install django-govbr-theme "django>=5.1,<5.2"
```

## Testes

```bash
# Testar versão específica
tox -e py312-django42

# Testar todas as versões
tox
```

## Referências

- [Python Release Schedule](https://peps.python.org/pep-0619/)
- [Django Supported Versions](https://www.djangoproject.com/download/#supported-versions)
