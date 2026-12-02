from django.shortcuts import render, get_object_or_404
from django.views import View

from control.views import ControlAccessMixin
from .models import SiteSettings, MenuItem
from .forms import SiteSettingsForm, MenuItemForm
from .services import invalidate_branding_cache


def _branding_context(request, form=None, saved=False):
    return {
        'form': form or SiteSettingsForm(instance=SiteSettings.load()),
        'menu_items': MenuItem.objects.all(),
        'menu_form': MenuItemForm(),
        'saved': saved,
    }


class BrandingSettingsView(ControlAccessMixin, View):
    def get(self, request):
        return render(request, 'control/branding.jinja', _branding_context(request))

    def post(self, request):
        settings_obj = SiteSettings.load()
        form = SiteSettingsForm(request.POST, request.FILES, instance=settings_obj)
        saved = False
        if form.is_valid():
            form.save()
            invalidate_branding_cache()
            saved = True
        return render(request, 'control/branding.jinja', _branding_context(request, form=form, saved=saved))


class MenuItemCreateView(ControlAccessMixin, View):
    def post(self, request):
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            invalidate_branding_cache()
        return render(request, 'control/partials/_menu_items.jinja', {
            'menu_items': MenuItem.objects.all(), 'menu_form': MenuItemForm(),
        })


class MenuItemUpdateView(ControlAccessMixin, View):
    def post(self, request, pk):
        item = get_object_or_404(MenuItem, pk=pk)
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            invalidate_branding_cache()
        return render(request, 'control/partials/_menu_items.jinja', {
            'menu_items': MenuItem.objects.all(), 'menu_form': MenuItemForm(),
        })


class MenuItemDeleteView(ControlAccessMixin, View):
    def post(self, request, pk):
        MenuItem.objects.filter(pk=pk).delete()
        invalidate_branding_cache()
        return render(request, 'control/partials/_menu_items.jinja', {
            'menu_items': MenuItem.objects.all(), 'menu_form': MenuItemForm(),
        })
