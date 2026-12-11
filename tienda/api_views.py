
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.http import Http404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework import status
from rest_framework.exceptions import ValidationError

from .models import Categoria, Juego, Pedido
from .serializers import (
    CategoriaSerializer,
    JuegoPublicoSerializer,
    PedidoSerializer,
    PedidoCreateSerializer,
    JuegoAdminSerializer
)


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
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_permissions(self):
        if self.request.method == 'PATCH':
            return [IsAdminUser()]

        return [AllowAny()]

    def get(self, request, juego_id):
        juegos = Juego.objects.select_related('categoria')

        if not request.user.is_authenticated or not request.user.is_staff:
            juegos = juegos.filter(disponible=True)

        juego = get_object_or_404(juegos, id=juego_id)

        if request.user.is_authenticated and request.user.is_staff:
            serializer = JuegoAdminSerializer(juego)
        else:
            serializer = JuegoPublicoSerializer(
                juego,
                context={'request': request}
            )

        return Response(serializer.data)

    def patch(self, request, juego_id):
        juego = get_object_or_404(
            Juego.objects.select_related('categoria'),
            id=juego_id
        )

        serializer = JuegoAdminSerializer(
            juego,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)


class PedidoListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'head', 'options']

    def get(self, request):
        pedidos = Pedido.objects.filter(
            usuario=request.user
        ).select_related('juego').order_by('-fecha_hora')

        serializer = PedidoSerializer(pedidos, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PedidoCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            juego = get_object_or_404(
                Juego.objects.select_for_update(),
                id=serializer.validated_data['juego'].id
            )

            if not juego.disponible:
                raise ValidationError({
                    'juego': 'Este juego no está disponible.'
                })

            cantidad = serializer.validated_data['cantidad']

            if juego.stock < cantidad:
                raise ValidationError({
                    'cantidad': f'No hay suficiente stock. Solo quedan {juego.stock} unidades disponibles.'
                })

            pedido = serializer.save(
                usuario=request.user,
                juego=juego,
                nombre_cliente=(
                    request.user.get_full_name() or request.user.username
                ),
                correo=request.user.email
            )

            juego.stock -= cantidad
            juego.save(update_fields=['stock'])

        respuesta = PedidoSerializer(pedido)
        return Response(respuesta.data, status=status.HTTP_201_CREATED)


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
