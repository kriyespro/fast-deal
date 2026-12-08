from django import forms

from .models import PageContent

TEXTAREA = (
    'mt-1 w-full rounded-lg border border-slate-200 px-3 py-2 text-sm font-mono '
    'focus:outline-none focus:border-orange-500'
)


class PageContentForm(forms.ModelForm):
    class Meta:
        model = PageContent
        fields = ('body_html',)
        widgets = {
            'body_html': forms.Textarea(attrs={'class': TEXTAREA, 'rows': 22}),
        }
