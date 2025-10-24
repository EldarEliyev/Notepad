from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('note_info/', include('notepad.templates_urls')),   # HTML əsaslı səhifələr
    path('api/', include('notepad.api_urls')),     # API əsaslı endpoint-lər
]
