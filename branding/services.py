import io

from django.core.cache import cache
from django.core.files.uploadedfile import InMemoryUploadedFile
from PIL import Image, ImageOps

from .models import SiteSettings, MenuItem

SETTINGS_CACHE_KEY = 'site_settings_v1'
MENU_CACHE_KEY = 'active_menu_items_v1'
CACHE_TTL = 300


def compress_image(uploaded_file, max_dimension=2000):
    """Downscale + re-encode an uploaded image so large mobile photos shrink
    well under the upload cap, instead of just raising the cap. Resizing
    alone (no quality loss beyond that) is usually enough since phone camera
    file size scales with pixel count."""
    image = Image.open(uploaded_file)
    image = ImageOps.exif_transpose(image)
    original_format = image.format or 'JPEG'

    if max(image.size) > max_dimension:
        image.thumbnail((max_dimension, max_dimension), Image.LANCZOS)

    buffer = io.BytesIO()
    save_kwargs = {'optimize': True}
    if original_format in ('JPEG', 'JPG'):
        if image.mode in ('RGBA', 'P'):
            image = image.convert('RGB')
        save_kwargs['quality'] = 85
    image.save(buffer, format=original_format, **save_kwargs)

    return InMemoryUploadedFile(
        buffer, uploaded_file.field_name, uploaded_file.name,
        uploaded_file.content_type, buffer.getbuffer().nbytes, uploaded_file.charset,
    )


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
