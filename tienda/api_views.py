
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import Categoria, Juego
from .serializers import CategoriaSerializer, JuegoPublicoSerializer


class CategoriaListAPIView(APIView):
    permission_classes = [AllowAny]
    http_method_names = ['get', 'head', 'options']

    def get(self, request):
        categorias = Categoria.objects.all().order_by('nombre')
        serializer = CategoriaSerializer(categorias, many=True)
        return Response(serializer.data)


class JuegoListAPIView(APIView):
    permission_classes = [AllowAny]
    http_method_names = ['get', 'head', 'options']

    def get(self, request):
        juegos = Juego.objects.filter(
            disponible=True
        ).select_related('categoria').order_by('nombre')

        categoria = request.query_params.get('categoria')
        buscar = request.query_params.get('buscar')

        if categoria:
            juegos = juegos.filter(categoria_id=categoria)

        if buscar:
            juegos = juegos.filter(nombre__icontains=buscar.strip())

        serializer = JuegoPublicoSerializer(
            juegos,
            many=True,
            context={'request': request}
        )

        return Response(serializer.data)


class JuegoDetalleAPIView(APIView):
    permission_classes = [AllowAny]
    http_method_names = ['get', 'head', 'options']

    def get(self, request, juego_id):
        juego = get_object_or_404(
            Juego.objects.select_related('categoria'),
            id=juego_id,
            disponible=True
        )

        serializer = JuegoPublicoSerializer(
            juego,
            context={'request': request}
        )

        return Response(serializer.data)
