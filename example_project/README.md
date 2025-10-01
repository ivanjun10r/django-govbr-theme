# Projeto de Exemplo - Django GovBR Theme

Este é um projeto Django de exemplo que demonstra o uso da biblioteca `django-govbr-theme`.

## Como executar

### 1. Certifique-se de que está no ambiente virtual correto

```bash
pyenv activate govbr_theme_env
```

### 2. Colete os arquivos estáticos

> **✨ Nota:** Os assets do GovBR DS já estão incluídos na biblioteca! Não é necessário executar `install_govbr_assets`.

```bash
python manage.py collectstatic --noinput
```

### 3. Execute as migrações (se necessário)

```bash
python manage.py migrate
```

### 4. Execute o servidor de desenvolvimento

```bash
python manage.py runserver
```

### 5. Acesse o exemplo

Abra seu navegador e acesse: http://127.0.0.1:8000/

Você verá uma página de exemplo usando os componentes do GovBR Design System.

## Estrutura

```
example_project/
├── example_project/
│   ├── __init__.py
│   ├── settings.py      # Configurações do Django
│   ├── urls.py          # URLs do projeto
│   └── wsgi.py
├── templates/
│   └── example.html     # Template de exemplo usando govbr/base.html
└── manage.py
```

## Recursos demonstrados

O template de exemplo (`templates/example.html`) demonstra:

- ✅ Uso do template base `govbr/base.html`
- ✅ Header personalizado com título
- ✅ Menu de navegação
- ✅ Cards do GovBR DS
- ✅ Botões em diferentes estilos
- ✅ Listas estilizadas
- ✅ Grid responsivo

## Personalização

Para criar suas próprias páginas:

1. Crie um novo template em `templates/`
2. Estenda o template base: `{% extends "govbr/base.html" %}`
3. Sobrescreva os blocos necessários (title, content, etc.)
4. Adicione a rota em `example_project/urls.py`
