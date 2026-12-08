from django.urls import path

from . import views

app_name = 'pages_admin'

urlpatterns = [
    path('', views.PageContentEditView.as_view(), name='page_content'),
    path('<str:slug>/', views.PageContentEditView.as_view(), name='page_content_save'),
]
