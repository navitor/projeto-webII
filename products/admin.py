<<<<<<< HEAD
from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'estoque', 'criado_em')
    prepopulated_fields = {"slug": ("nome",)}
=======
from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'estoque', 'criado_em')
    prepopulated_fields = {"slug": ("nome",)}
>>>>>>> d14a300608998e26739299033485cc14190cc18f
