from django.contrib.auth.models import Group, Permission


ROLES_CONFIG = {
    'Admin': [],
    'Magasinier': [
        'view_product',
        'add_stockmovement',
        'view_stockmovement',
        'view_supplier',
        'view_category',
    ],
    'Responsable Stock': [
        'add_product',
        'change_product',
        'view_product',
        'delete_product',
        'add_stockmovement',
        'change_stockmovement',
        'view_stockmovement',
        'add_supplier',
        'change_supplier',
        'view_supplier',
        'delete_supplier',
        'add_category',
        'change_category',
        'view_category',
        'delete_category',
    ],
}


def configure_system_roles(stdout=None, style=None):
    for role_name, perms in ROLES_CONFIG.items():
        group, created = Group.objects.get_or_create(name=role_name)
        group.permissions.clear()
        for codename in perms:
            try:
                perm = Permission.objects.get(codename=codename)
                group.permissions.add(perm)
            except Permission.DoesNotExist:
                if stdout and style:
                    stdout.write(style.WARNING(f"Permission introuvable: {codename}"))

        if stdout and style:
            action = "cree" if created else "mis a jour"
            stdout.write(style.SUCCESS(f"Role {action}: {role_name}"))


def ensure_system_roles():
    if not Group.objects.filter(name__in=ROLES_CONFIG.keys()).exists():
        configure_system_roles()
