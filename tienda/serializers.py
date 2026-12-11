
from rest_framework import serializers
from .models import Categoria, Juego, Pedido


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class JuegoPublicoSerializer(serializers.ModelSerializer):
    categoria = serializers.CharField(source='categoria.nombre', read_only=True)
    agotado = serializers.SerializerMethodField()
    imagen = serializers.SerializerMethodField()

    class Meta:
        model = Juego
        fields = [
            'id',
            'nombre',
            'categoria',
            'precio',
            'stock',
            'agotado',
            'imagen'
        ]

    def get_agotado(self, obj):
        return obj.stock == 0

    def get_imagen(self, obj):
        request = self.context.get('request')

        if obj.imagen and request:
            return request.build_absolute_uri(obj.imagen.url)

        return None


class PedidoSerializer(serializers.ModelSerializer):
    juego_nombre = serializers.CharField(source='juego.nombre', read_only=True)

    class Meta:
        model = Pedido
        fields = [
            'id',
            'codigo',
            'juego',
            'juego_nombre',
            'nombre_cliente',
            'correo',
            'telefono',
            'cantidad',
            'fecha_hora'
        ]
        read_only_fields = fields
