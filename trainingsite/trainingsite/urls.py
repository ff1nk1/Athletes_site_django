"""
URL configuration for trainingsite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from first_block import views
from first_block.sitemap import PostSiteMap
from . import settings
from .general_funcs import error_404_func
from debug_toolbar.toolbar import debug_toolbar_urls
from django.contrib.sitemaps.views import sitemap
sitemaps = {
    'posts': PostSiteMap,
}
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('first_block.urls')),
    path('users/',include('users.urls',namespace='users')),#функция include позволяет не держать все запросы в модуле с сайтом, она даёт возможность
    #вынести их в тот же блок, чтобы не нарушать целостность и независимость каждого приложения
    #теперь же всё берётся из нужного нам приложения
    path("social-auth/", include('social_django.urls', namespace="social")),
    path('captcha/', include('captcha.urls')),
    path('sitemapxml',sitemap,{'sitemaps':sitemaps},name='django.contrib.sitemaps.views.Sitemap'),
] +debug_toolbar_urls()
handler404 = error_404_func

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

admin.site.site_header = 'Админка для сайта про качков'