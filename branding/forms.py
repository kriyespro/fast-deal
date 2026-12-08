from django import forms

from .models import SiteSettings, MenuItem
from .services import compress_image

INPUT = 'mt-1 w-full rounded-lg border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-orange-500'
FILE_INPUT = 'mt-1 w-full text-sm'
MAX_IMAGE_BYTES = 10 * 1024 * 1024


class SiteSettingsForm(forms.ModelForm):
    def _clean_image(self, field_name):
        f = self.cleaned_data.get(field_name)
        # Only touch a file actually uploaded this request. When the admin
        # submits without choosing a new file, cleaned_data holds the
        # existing, already-saved FieldFile instead — stat'ing .size on that
        # hits the filesystem and raises FileNotFoundError if the on-disk
        # file is ever missing (e.g. a stale/orphaned reference), crashing
        # every future save, not just a size check.
        if field_name in self.files and f:
            if f.size > MAX_IMAGE_BYTES:
                raise forms.ValidationError('Image must be 10MB or smaller.')
            try:
                f = compress_image(f)
            except Exception:
                pass
        return f

    def clean_logo(self):
        return self._clean_image('logo')

    def clean_favicon(self):
        return self._clean_image('favicon')

    def clean_banner_image(self):
        return self._clean_image('banner_image')

    class Meta:
        model = SiteSettings
        exclude = ('updated_at',)
        widgets = {
            'site_name': forms.TextInput(attrs={'class': INPUT}),
            'tagline': forms.TextInput(attrs={'class': INPUT}),
            'logo': forms.ClearableFileInput(attrs={'class': FILE_INPUT}),
            'favicon': forms.ClearableFileInput(attrs={'class': FILE_INPUT}),
            'banner_image': forms.ClearableFileInput(attrs={'class': FILE_INPUT}),
            'banner_headline': forms.TextInput(attrs={'class': INPUT}),
            'banner_subheadline': forms.TextInput(attrs={'class': INPUT}),
            'banner_subtext': forms.Textarea(attrs={'class': INPUT, 'rows': 2}),
            'footer_description': forms.Textarea(attrs={'class': INPUT, 'rows': 3}),
            'footer_phone': forms.TextInput(attrs={'class': INPUT}),
            'footer_email': forms.EmailInput(attrs={'class': INPUT}),
            'footer_address': forms.TextInput(attrs={'class': INPUT}),
            'social_facebook': forms.URLInput(attrs={'class': INPUT, 'placeholder': 'https://facebook.com/...'}),
            'social_instagram': forms.URLInput(attrs={'class': INPUT, 'placeholder': 'https://instagram.com/...'}),
            'social_twitter': forms.URLInput(attrs={'class': INPUT, 'placeholder': 'https://twitter.com/...'}),
            'social_youtube': forms.URLInput(attrs={'class': INPUT, 'placeholder': 'https://youtube.com/...'}),
            'social_linkedin': forms.URLInput(attrs={'class': INPUT, 'placeholder': 'https://linkedin.com/...'}),
            'copyright_text': forms.TextInput(attrs={'class': INPUT}),
        }


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ('label', 'url', 'order', 'is_active', 'open_in_new_tab')
        widgets = {
            'label': forms.TextInput(attrs={'class': INPUT, 'placeholder': 'e.g. Buy'}),
            'url': forms.TextInput(attrs={'class': INPUT, 'placeholder': '/listings/'}),
            'order': forms.NumberInput(attrs={'class': INPUT}),
        }
