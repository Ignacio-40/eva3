
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Categoria, Juego, Pedido
from .serializers import CategoriaSerializer, JuegoPublicoSerializer, PedidoSerializer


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


class PedidoListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'head', 'options']

    def get(self, request):
        pedidos = Pedido.objects.filter(
            usuario=request.user
        ).select_related('juego').order_by('-fecha_hora')

        serializer = PedidoSerializer(pedidos, many=True)
        return Response(serializer.data)


class PedidoDetalleAPIView(APIView):
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'head', 'options']

    def get(self, request, pedido_id):
        pedido = get_object_or_404(
            Pedido.objects.select_related('juego'),
            id=pedido_id,
            usuario=request.user
        )

        serializer = PedidoSerializer(pedido)
        return Response(serializer.data)
