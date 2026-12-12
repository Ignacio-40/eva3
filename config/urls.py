
from django.urls import path, include, re_path
from django.contrib import admin
from django.conf import settings
from django.views.static import serve
from django.contrib.auth import views as auth_views
from tienda.views import (
    catalogo,
    detalle_juego,
    comprobante_pedido,
    registro,
    mis_pedidos
)
from tienda.forms import LoginForm

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', catalogo, name='catalogo'),
    path('juego/<int:juego_id>/', detalle_juego, name='detalle_juego'),
    path('pedido/<uuid:codigo>/', comprobante_pedido, name='comprobante_pedido'),
    path('mis-pedidos/', mis_pedidos, name='mis_pedidos'),

    path('login/', auth_views.LoginView.as_view(
        template_name='login.html',
        authentication_form=LoginForm
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', registro, name='registro'),
    path('api/', include('tienda.api_urls')),
]

if settings.DEBUG:
    urlpatterns += [
        re_path(
            r'^media/(?P<path>.*)$',
            serve,
            {'document_root': settings.MEDIA_ROOT}
        )
    ]
else:
    urlpatterns += [
        re_path(
            r'^media/(?P<path>.*)$',
            serve,
            {'document_root': settings.MEDIA_ROOT}
        )
    ]
