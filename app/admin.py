from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import *

class AdminUsuario(UserAdmin):
    model = Usuario
    list_display = ('email', 'nome', 'cpf', 'is_staff', 'is_active',)
    list_display_links = ('email', 'nome',)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Permissões', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Informações Pessoais', {'fields': ('nome', 'cpf', 'numero', 'rua', 'bairro', 'cidade', 'estado')}),
    )
    filter_horizontal = ('groups', 'user_permissions',)
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nome', 'cpf', 'numero', 'rua', 'bairro', 'cidade', 'estado', 'password1', 'password2')}
        ),
    )
    ordering = ('email',)

admin.site.register(Usuario)
admin.site.register(Categoria)
admin.site.register(Produtos)
admin.site.register(Pecas)
admin.site.register(Pedido)
admin.site.register(CartaoCredito)
admin.site.register(Devolucao)
admin.site.register(Carrinho)
admin.site.register(ItemCarrinho)
admin.site.register(ItemPedido)