from django.core.cache import cache

from .models import SiteSettings, MenuItem

SETTINGS_CACHE_KEY = 'site_settings_v1'
MENU_CACHE_KEY = 'active_menu_items_v1'
CACHE_TTL = 300


def get_site_settings():
    settings_obj = cache.get(SETTINGS_CACHE_KEY)
    if settings_obj is None:
        settings_obj = SiteSettings.load()
        cache.set(SETTINGS_CACHE_KEY, settings_obj, CACHE_TTL)
    return settings_obj


def get_active_menu_items():
    items = cache.get(MENU_CACHE_KEY)
    if items is None:
        items = list(MenuItem.objects.filter(is_active=True))
        cache.set(MENU_CACHE_KEY, items, CACHE_TTL)
    return items


def invalidate_branding_cache():
    cache.delete(SETTINGS_CACHE_KEY)
    cache.delete(MENU_CACHE_KEY)
