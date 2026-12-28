from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from recommendation.views import home_view # Ye import zaroori hai

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'), # Home page yahan hai
    path('accounts/', include('accounts.urls')), 
    path('dashboard/', include('recommendation.urls')), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)