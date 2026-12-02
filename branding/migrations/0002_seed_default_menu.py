from django.db import migrations

DEFAULT_MENU_ITEMS = [
    ('Buy', '/listings/', 1),
    ('Brokers', '/agents/', 2),
    ('Localities', '/neighborhoods/', 3),
    ('Blog', '/blog/', 4),
    ('About', '/about/', 5),
]


def seed_menu(apps, schema_editor):
    MenuItem = apps.get_model('branding', 'MenuItem')
    if MenuItem.objects.exists():
        return
    for label, url, order in DEFAULT_MENU_ITEMS:
        MenuItem.objects.create(label=label, url=url, order=order)


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('branding', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_menu, noop),
    ]
