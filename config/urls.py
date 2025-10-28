"""
URL configuration for gardasakhva rugby team website.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rugby.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Customize admin site header
admin.site.site_header = "გარდასახვა Rugby Admin"
admin.site.site_title = "გარდასახვა Admin"
admin.site.index_title = "Welcome to გარდასახვა Rugby Management"
