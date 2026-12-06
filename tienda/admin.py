
from django.contrib import admin
from .models import Categoria, Juego, Pedido


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    search_fields = ('nombre',)


@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre',
        'categoria',
        'precio',
        'stock',
        'disponible'
    )
    list_filter = ('categoria', 'disponible')
    search_fields = ('nombre',)


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        'codigo',
        'usuario',
        'nombre_cliente',
        'juego',
        'cantidad',
        'fecha_hora'
    )

    list_filter = ('fecha_hora', 'usuario')
    search_fields = (
        'codigo',
        'nombre_cliente',
        'correo',
        'usuario__username',
        'juego__nombre'
    )

    readonly_fields = ('codigo', 'fecha_hora')

    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'usuario',
            'juego'
        )
