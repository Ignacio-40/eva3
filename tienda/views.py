from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Juego, Categoria, Pedido
from .forms import PedidoForm

def catalogo(request):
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
    juego = get_object_or_404(Juego, id=juego_id, disponible=True)

    if request.method == 'POST':
        if juego.stock <= 0:
            messages.error(request, "Este juego está agotado y no admite pedidos.")
            return redirect('detalle_juego', juego_id=juego.id)

        form = PedidoForm(request.POST, juego=juego)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.juego = juego
            pedido.save()

            # Descuento automático de stock
            juego.stock -= pedido.cantidad
            juego.save()

            # Redirige al comprobante (evita duplicados si el usuario recarga con F5)
            return redirect('comprobante_pedido', codigo=pedido.codigo)
    else:
        form = PedidoForm(juego=juego)

    return render(request, 'detalle_juego.html', {
        'juego': juego,
        'form': form,
    })

def comprobante_pedido(request, codigo):
    pedido = get_object_or_404(Pedido, codigo=codigo)
    total = pedido.juego.precio * pedido.cantidad
    return render(request, 'comprobante_pedido.html', {
        'pedido': pedido,
        'total': total,
    })
