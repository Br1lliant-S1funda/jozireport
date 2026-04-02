from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('reports/', include('reports.urls')),
    # Redirect root → submit form
    path('', lambda request: redirect('submit_report')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)