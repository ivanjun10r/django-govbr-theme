"""Django management command to install GovBR Design System assets."""

import shutil
import subprocess
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    """Install GovBR Design System static assets."""

    help = "Instala os assets do GovBR Design System (node_modules)"

    def add_arguments(self, parser):
        """Add command arguments."""
        parser.add_argument(
            "--package-manager",
            type=str,
            default="npm",
            choices=["npm", "yarn"],
            help="Gerenciador de pacotes a ser usado (npm ou yarn)",
        )
        parser.add_argument(
            "--skip-install",
            action="store_true",
            help="Pula a instalação do npm/yarn e apenas copia os arquivos",
        )

    def handle(self, *args, **options):
        """Execute the command."""
        package_manager = options["package_manager"]
        skip_install = options["skip_install"]

        # Localiza o diretório raiz do pacote django-govbr-theme
        package_root = Path(__file__).resolve().parent.parent.parent.parent.parent
        package_json = package_root / "package.json"
        node_modules = package_root / "node_modules"

        # Diretório de destino dos static files
        static_dest = Path(__file__).resolve().parent.parent.parent / "static" / "govbr"

        self.stdout.write(f"Diretório do pacote: {package_root}")
        self.stdout.write(f"package.json: {package_json}")

        if not package_json.exists():
            raise CommandError(
                f"package.json não encontrado em {package_json}. "
                "Certifique-se de que o django-govbr-theme está instalado corretamente."
            )

        # Instala dependências npm/yarn
        if not skip_install:
            self.stdout.write(self.style.SUCCESS(f"Instalando dependências com {package_manager}..."))
            try:
                subprocess.run(
                    [package_manager, "install"], cwd=package_root, check=True, capture_output=True, text=True
                )
                self.stdout.write(self.style.SUCCESS("✓ Dependências instaladas com sucesso!"))
            except subprocess.CalledProcessError as e:
                raise CommandError(f"Erro ao executar {package_manager} install: {e.stderr}") from e
            except FileNotFoundError as e:
                raise CommandError(
                    f"{package_manager} não encontrado. Instale o Node.js e {package_manager} primeiro."
                ) from e

        # Verifica se node_modules existe
        if not node_modules.exists():
            raise CommandError(
                f"node_modules não encontrado em {node_modules}. Execute primeiro: {package_manager} install"
            )

        # Copia os arquivos do GovBR DS para o diretório static
        self.stdout.write(self.style.SUCCESS("Copiando assets do GovBR DS..."))

        # Diretório a ser copiado
        govbr_core = node_modules / "@govbr-ds" / "core" / "dist"

        # Cria diretório de destino
        static_dest.mkdir(parents=True, exist_ok=True)

        # Copia core
        if govbr_core.exists():
            core_dest = static_dest / "core"
            if core_dest.exists():
                shutil.rmtree(core_dest)
            shutil.copytree(govbr_core, core_dest)
            self.stdout.write(self.style.SUCCESS(f"✓ @govbr-ds/core copiado para {core_dest}"))
        else:
            raise CommandError(
                f"Diretório {govbr_core} não encontrado. Verifique se o npm install foi executado corretamente."
            )

        self.stdout.write(self.style.SUCCESS("\n✅ Assets do GovBR DS instalados com sucesso!"))
        self.stdout.write("\nPara usar em seus templates, adicione:")
        self.stdout.write("  {% load static %}")
        self.stdout.write('  <link rel="stylesheet" href="{% static \'govbr/core/core.min.css\' %}">')
        self.stdout.write("  <script src=\"{% static 'govbr/core/core.min.js' %}\"></script>")
