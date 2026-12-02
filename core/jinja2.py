from django.templatetags.static import static as _static
from django.urls import reverse as _reverse
from django.contrib import messages
from jinja2 import Environment


def url(name, *args, **kwargs):
    if args:
        return _reverse(name, args=args)
    elif kwargs:
        return _reverse(name, kwargs=kwargs)
    return _reverse(name)


def environment(**options):
    from branding.services import get_site_settings, get_active_menu_items

    env = Environment(**options)
    env.globals.update({
        'static': _static,
        'url': url,
        'get_messages': messages.get_messages,
        'site_settings': get_site_settings,
        'menu_items': get_active_menu_items,
    })
    return env
