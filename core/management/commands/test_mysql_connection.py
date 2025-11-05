from django.core.management.base import BaseCommand, CommandError
from django.db import connections
from django.db.utils import OperationalError


class Command(BaseCommand):
    """Tests the configured MySQL database connection."""

    help = "Tests that the configured MySQL database is reachable."

    def add_arguments(self, parser):
        parser.add_argument(
            "--alias",
            default="default",
            help="Django database alias to test (default: 'default').",
        )

    def handle(self, *args, **options):
        alias = options["alias"]

        if alias not in connections.databases:
            raise CommandError(f"Database alias '{alias}' is not defined in settings.DATABASES.")

        connection = connections[alias]
        engine = connection.settings_dict.get("ENGINE", "")

        if "mysql" not in engine.lower():
            raise CommandError(
                f"Database alias '{alias}' does not use a MySQL engine (ENGINE='{engine}')."
            )

        self.stdout.write(f"Testing MySQL connection for alias '{alias}'...")

        try:
            connection.ensure_connection()
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
        except OperationalError as exc:
            raise CommandError(f"Unable to connect to database '{alias}': {exc}") from exc

        server_version = getattr(connection, "mysql_version", None)
        if server_version is None:
            try:
                server_version = connection.get_server_version()
            except AttributeError:
                server_version = None

        version_display = None
        if isinstance(server_version, (tuple, list)):
            version_display = ".".join(str(part) for part in server_version)
        elif server_version:
            version_display = str(server_version)

        success_message = self.style.SUCCESS(
            f"Successfully connected to database '{alias}'."
        )
        if version_display:
            success_message += f" MySQL server version: {version_display}."

        self.stdout.write(success_message)
