from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from orders import views as order_views   # ✅ import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),   # accounts app
    path('products/', include('products.urls')),   # products app
    path('orders/', include('orders.urls')),       # orders app
    path('', order_views.dashboard, name='home'),  # ✅ homepage → dashboard
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
