from django.shortcuts import render, get_object_or_404
from .models import Juego, Categoria

def catalogo(request):
    # Muestra solo los juegos marcados como disponibles
    juegos = Juego.objects.filter(disponible=True)
    categorias = Categoria.objects.all()

    busqueda = request.GET.get('q', '')
    categoria_id = request.GET.get('categoria', '')

    if busqueda:
        juegos = juegos.filter(nombre__icontains=busqueda)

    if categoria_id:
        juegos = juegos.filter(categoria_id=categoria_id)

    contexto = {
        'juegos': juegos,
        'categorias': categorias,
        'busqueda': busqueda,
        'categoria_seleccionada': categoria_id,
    }
    return render(request, 'catalogo.html', contexto)

def detalle_juego(request, juego_id):
    # Si no existe o disponible=False, lanza error 404
    juego = get_object_or_404(Juego, id=juego_id, disponible=True)
    return render(request, 'detalle_juego.html', {'juego': juego})
