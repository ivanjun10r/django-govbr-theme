# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [0.1.0] - 2025-09-30

### Adicionado

**Core:**
- Integração completa com GovBR Design System (@govbr-ds/core v3.6.2)
- Template base "Largura Fixa com Menu Flutuante" (layout oficial do GovBR DS)
- Suporte para Django 4.2 LTS, 5.0 e 5.1
- Suporte para Python 3.10, 3.11, 3.12 e 3.13
- Comando de gerenciamento `install_govbr_assets` para instalação de assets
- Layout configurável: largura fixa (`container-lg`) ou fluida (`container-fluid`)

**Componentes:**
- Header com logo, busca, avatar/login e funcionalidades
- Menu lateral flutuante com suporte a itens aninhados
- Footer multi-coluna configurável com redes sociais
- Breadcrumb dinâmico (não aparece na home)
- Avatar com dropdown (Perfil, Configurações, Sair)
- Sistema de mensagens Django integrado
- Componente de redes sociais (Facebook, Twitter, Instagram, LinkedIn, YouTube, WhatsApp, RSS)

**Acessibilidade:**
- Skip Links (Alt+1, Alt+2, Alt+3, Alt+4)
- Navegação por teclado completa
- Labels e ARIA attributes

**Template Tags:**
- `govbr_header` - Renderiza header
- `govbr_menu` - Renderiza menu lateral
- `govbr_footer` - Renderiza footer
- `govbr_avatar` - Renderiza avatar/login
- `govbr_breadcrumb` - Renderiza breadcrumb

**Context Processors:**
- `govbr_context` - Variáveis globais do portal
- `govbr_menu` - Itens de menu com marcação de ativo

**Example Project:**
- 6 páginas de exemplo com navegação hierárquica
- Sistema de login/logout com mensagens de feedback
- Formulário de consulta com validação
- Menu lateral com subitens

**Ferramentas de Desenvolvimento:**
- Testes automatizados (pytest + tox)
- CI/CD com GitHub Actions (matriz: Python 3.10-3.13 × Django 4.2, 5.0, 5.1)
- Pre-commit hooks (ruff, bandit)
- Cobertura de código (coverage + Codecov)
- Versionamento semântico (bump-my-version)

[0.1.0]: https://github.com/ivanjun10r/django_govbr_theme/releases/tag/v0.1.0
