
from django.urls import path

from .api_views import (
    CategoriaListAPIView,
    JuegoListAPIView,
    JuegoDetalleAPIView
)

urlpatterns = [
    path('categorias/', CategoriaListAPIView.as_view(), name='api_categorias'),
    path('juegos/', JuegoListAPIView.as_view(), name='api_juegos'),
    path('juegos/<int:juego_id>/', JuegoDetalleAPIView.as_view(), name='api_juego_detalle'),
]
