
from django.urls import path
from .api_views import CategoriaListAPIView, JuegoListAPIView

urlpatterns = [
    path('categorias/', CategoriaListAPIView.as_view(), name='api_categorias'),
    path('juegos/', JuegoListAPIView.as_view(), name='api_juegos'),
]
