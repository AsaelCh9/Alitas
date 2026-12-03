from django.core.paginator import Paginator
from django.db.models import Q, Count, Sum, F
from django.contrib.auth.models import User
from .models import Producto, Categoria, Pedido

def filtrar_y_paginar_productos(request, queryset_base, por_pagina=8):
    """Filtra por nombre y categoría, y pagina conservando los parámetros GET."""
    busqueda = request.GET.get('q', '').strip()
    categoria_id = request.GET.get('categoria', '').strip()

    if busqueda:
        queryset_base = queryset_base.filter(
            Q(nombre__icontains=busqueda) | Q(descripcion__icontains=busqueda)
        )

    if categoria_id.isdigit():
        queryset_base = queryset_base.filter(categoria_id=int(categoria_id))

    paginator = Paginator(queryset_base, por_pagina)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return {
        'page_obj': page_obj,
        'productos': page_obj.object_list,
        'busqueda': busqueda,
        'categoria_seleccionada': int(categoria_id) if categoria_id.isdigit() else '',
    }

def obtener_estadisticas_dashboard():
    """Obtiene todas las métricas del sistema en consultas ORM optimizadas."""
    resumen_productos = Producto.objects.aggregate(
        total=Count('id'),
        con_existencias=Count('id', filter=Q(stock__gt=0, disponible=True)),
        stock_bajo_agotado=Count('id', filter=Q(stock__lte=5)),
    )

    resumen_ventas = Pedido.objects.aggregate(
        total_ventas=Count('id'),
        unidades_vendidas=Sum('cantidad'),
        ingresos_totales=Sum(F('cantidad') * F('producto__precio')),
    )

    return {
        'total_productos': resumen_productos['total'] or 0,
        'productos_con_stock': resumen_productos['con_existencias'] or 0,
        'productos_stock_bajo': resumen_productos['stock_bajo_agotado'] or 0,
        'total_categorias': Categoria.objects.count(),
        'total_usuarios': User.objects.count(),
        'total_ventas': resumen_ventas['total_ventas'] or 0,
        'ingresos_totales': resumen_ventas['ingresos_totales'] or 0,
        'productos_alerta': Producto.objects.select_related('categoria').filter(stock__lte=5).order_by('stock')[:5],
        'ultimos_pedidos': Pedido.objects.select_related('usuario', 'producto').order_by('-fecha')[:6],
    }