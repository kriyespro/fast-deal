from django.db import models


class SiteSettings(models.Model):
    """Singleton (always pk=1) holding site-wide branding — editable from
    Mission Control so logo/banner/footer/menu never need a server login."""

    site_name = models.CharField(max_length=100, default='PropSurat')
    tagline = models.CharField(max_length=150, blank=True, default='Surat Property Portal')
    logo = models.ImageField(upload_to='branding/', blank=True)
    favicon = models.ImageField(upload_to='branding/', blank=True)

    banner_image = models.ImageField(upload_to='branding/', blank=True)
    banner_headline = models.CharField(max_length=200, blank=True, default='Apna Ghar Dhundo')
    banner_subheadline = models.CharField(max_length=200, blank=True, default='Sahi Deal Ke Saath')
    banner_subtext = models.TextField(
        blank=True,
        default='Surat ka trusted property portal — Vesu se Adajan, Athwa se Pal. '
                'Verified listings, RERA brokers. Broker se milao, ghar dhundo!',
    )

    footer_description = models.TextField(
        blank=True,
        default='Surat ka trusted multi-broker property portal — Vesu se Adajan, Athwa se Pal. '
                '1 sheher, 1 goal: Aapka Apna Ghar.',
    )
    footer_phone = models.CharField(max_length=20, blank=True)
    footer_email = models.EmailField(blank=True)
    footer_address = models.CharField(max_length=255, blank=True)
    social_facebook = models.URLField(blank=True)
    social_instagram = models.URLField(blank=True)
    social_twitter = models.URLField(blank=True)
    social_youtube = models.URLField(blank=True)
    social_linkedin = models.URLField(blank=True)
    copyright_text = models.CharField(
        max_length=200, blank=True,
        default='© 2026 PropSurat. All rights reserved. Surat · Gujarat · RERA Compliant.',
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return 'Site Settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class MenuItem(models.Model):
    """One top-nav link, admin-managed from Mission Control."""

    label = models.CharField(max_length=50)
    url = models.CharField(max_length=255, help_text='e.g. /listings/ or https://example.com')
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    open_in_new_tab = models.BooleanField(default=False)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.label
