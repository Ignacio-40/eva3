
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import Categoria, Juego
from .serializers import CategoriaSerializer, JuegoPublicoSerializer


class CategoriaListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        categorias = Categoria.objects.all().order_by('nombre')
        serializer = CategoriaSerializer(categorias, many=True)
        return Response(serializer.data)


class JuegoListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        juegos = Juego.objects.filter(disponible=True).select_related(
            'categoria'
        ).order_by('nombre')

        serializer = JuegoPublicoSerializer(
            juegos,
            many=True,
            context={'request': request}
        )

        return Response(serializer.data)
