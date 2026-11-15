from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from tienda.views import catalogo, detalle_juego  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', catalogo, name='catalogo'),
    path('juego/<int:juego_id>/', detalle_juego, name='detalle_juego'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
