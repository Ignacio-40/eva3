
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Juego, Categoria, Pedido
from .forms import PedidoForm, RegistroForm


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('catalogo')
    else:
        form = RegistroForm()

    form.fields['username'].label = 'Nombre de usuario'
    form.fields['password1'].label = 'Contraseña'
    form.fields['password2'].label = 'Confirmar contraseña'

    return render(request, 'registro.html', {'form': form})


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
        if not request.user.is_authenticated:
            return redirect(f'/login/?next=/juego/{juego.id}/')

        if juego.stock <= 0:
            messages.error(
                request,
                'Este juego está agotado y no admite pedidos.'
            )
            return redirect('detalle_juego', juego_id=juego.id)

        form = PedidoForm(request.POST, juego=juego)

        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.juego = juego
            pedido.usuario = request.user
            pedido.nombre_cliente = (
                request.user.get_full_name() or request.user.username
            )
            pedido.correo = request.user.email
            pedido.save()

            juego.stock -= pedido.cantidad
            juego.save()

            return redirect(
                'comprobante_pedido',
                codigo=pedido.codigo
            )
    else:
        form = PedidoForm(juego=juego)

    return render(request, 'detalle_juego.html', {
        'juego': juego,
        'form': form,
    })


@login_required(login_url='login')
def mis_pedidos(request):
    pedidos = Pedido.objects.filter(
        usuario=request.user
    ).select_related('juego').order_by('-fecha_hora')

    pedidos_lista = []

    for pedido in pedidos:
        total = pedido.juego.precio * pedido.cantidad
        total_formateado = '${:,.0f}'.format(total).replace(',', '.')

        pedidos_lista.append({
            'pedido': pedido,
            'total': total_formateado
        })

    return render(request, 'mis_pedidos.html', {
        'pedidos': pedidos_lista
    })


@login_required(login_url='login')
def comprobante_pedido(request, codigo):
    pedido = get_object_or_404(
        Pedido,
        codigo=codigo,
        usuario=request.user
    )

    total = pedido.juego.precio * pedido.cantidad

    return render(request, 'comprobante_pedido.html', {
        'pedido': pedido,
        'total': total,
    })
