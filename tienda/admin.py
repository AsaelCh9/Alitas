from django.contrib import admin
from .models import Categoria, Producto, Pedido, Carrito, ItemCarrito

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'disponible')
    list_filter = ('categoria', 'disponible')
    search_fields = ('nombre',)

admin.site.register(Categoria)
admin.site.register(Pedido)
admin.site.register(Carrito)
admin.site.register(ItemCarrito)