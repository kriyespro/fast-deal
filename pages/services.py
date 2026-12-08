from django.core.cache import cache

from .models import PageContent

CACHE_TTL = 300


def _cache_key(slug):
    return f'page_content_{slug}'


def get_page_content(slug):
    html = cache.get(_cache_key(slug))
    if html is None:
        obj = PageContent.objects.filter(slug=slug).first()
        html = obj.body_html if obj else ''
        cache.set(_cache_key(slug), html, CACHE_TTL)
    return html


def invalidate_page_content_cache(slug):
    cache.delete(_cache_key(slug))
