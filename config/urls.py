from django.contrib import admin
from django.urls import path, include
from users.views import home_view  # Home view for root URL
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include app routes
    path('users/', include('users.urls')),     # Login, signup, dashboard
    path('events/', include('events.urls')),   # Booking, event handling

    # Home page (public or dashboard logic inside home_view)
    path('', home_view, name='home'),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
