
from django.urls import path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

from .api_views import (
    CategoriaListAPIView,
    JuegoListAPIView,
    JuegoDetalleAPIView,
    PedidoListAPIView,
    PedidoDetalleAPIView
)

urlpatterns = [
    path('categorias/', CategoriaListAPIView.as_view(), name='api_categorias'),
    path('juegos/', JuegoListAPIView.as_view(), name='api_juegos'),
    path('juegos/<int:juego_id>/', JuegoDetalleAPIView.as_view(), name='api_juego_detalle'),

    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('pedidos/', PedidoListAPIView.as_view(), name='api_pedidos'),
    path('pedidos/<int:pedido_id>/', PedidoDetalleAPIView.as_view(), name='api_pedido_detalle'),
]
