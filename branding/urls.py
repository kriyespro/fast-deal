from django.urls import path
from . import views

app_name = 'branding'
urlpatterns = [
    path('', views.BrandingSettingsView.as_view(), name='settings'),
    path('menu/', views.MenuItemCreateView.as_view(), name='menu_create'),
    path('menu/<int:pk>/', views.MenuItemUpdateView.as_view(), name='menu_update'),
    path('menu/<int:pk>/delete/', views.MenuItemDeleteView.as_view(), name='menu_delete'),
]
