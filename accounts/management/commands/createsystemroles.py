from django.core.management.base import BaseCommand
from accounts.roles import configure_system_roles


class Command(BaseCommand):
    help = "Cree les roles systeme : Admin, Magasinier, Responsable Stock"

    def handle(self, *args, **kwargs):
        configure_system_roles(self.stdout, self.style)
        self.stdout.write(self.style.SUCCESS("Roles systeme configures avec succes."))
