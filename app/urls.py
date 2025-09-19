from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'produtos', ProdutosViewSet)
router.register(r'pecas', PecasViewSet)
router.register(r'pedidos', PedidoViewSet)
router.register(r'cartoes', CartaoCreditoViewSet)
router.register(r'devolucoes', DevolucaoViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/carrinho/adicionar/', AdicionarAoCarrinho.as_view(), name='adicionar_ao_carrinho'),
    path('api/carrinho/', VerCarrinho.as_view(), name='ver_carrinho'),
    path('api/pedido/finalizar/', FinalizarPedido.as_view(), name='finalizar_pedido'),
    path('produtos/', lista_produtos, name='lista_produtos'),
]
