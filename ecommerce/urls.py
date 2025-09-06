from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse

# Simple homepage view
def home(request):
    return HttpResponse("<h1>Welcome to the E-commerce Site</h1><p>Go to <a href='/products/'>Products</a> or <a href='/orders/'>Orders</a></p>")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),   # if you have an accounts app
    path('products/', include('products.urls')),   # products app
    path('orders/', include('orders.urls')),       # orders app
    path('', home, name='home'),                   # homepage route
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
