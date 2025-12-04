
from django.contrib import admin
from .models import Producto # IMPORTA LA CLASE PRODUCTO DE MODELS.PY

# Register your models here.

# OPCIONAL: Personalización de la vista del modelo en el Admin

class ProductoAdmin(admin.ModelAdmin):
    # campos que se muestran en la tabla de listado (ejemplo: /admin/tienda/producto/)
    list_display = ('nombre', 'precio', 'id')  # Campos a mostrar en la lista
    search_fields = ('nombre','descripcion')  # Campos por los que se puede buscar
    readonly_fields = ('id',)    # campo de solo lectura (no se pueden editar al crear/modificar)


    # REGISTRO FINAL DEL MODELO EN EL ADMINISTRADOR DE DJANGO

    # el comando clave: registra el modelo producto y usa la personalizacion ProductoAdmin
admin.site.register(Producto, ProductoAdmin)