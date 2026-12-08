from django.db import models


class PageContent(models.Model):
    ABOUT = 'about'
    CONTACT = 'contact'
    SLUG_CHOICES = [(ABOUT, 'About'), (CONTACT, 'Contact')]

    slug = models.CharField(max_length=20, choices=SLUG_CHOICES, unique=True)
    body_html = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.get_slug_display()
