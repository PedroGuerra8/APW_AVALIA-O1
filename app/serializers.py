from rest_framework import serializers
from .models import *

class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'

class ProdutosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produtos
        fields = '__all__'

class PecasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pecas
        fields = '__all__'

class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = '__all__'

class CartaoCreditoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartaoCredito
        fields = '__all__'

class DevolucaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Devolucao
        fields = '__all__'

class ItemCarrinhoSerializer(serializers.ModelSerializer):
    produto = ProdutosSerializer(read_only=True)  

    class Meta:
        model = ItemCarrinho
        fields = ['id', 'produto', 'quantidade']

class ItemPedidoSerializer(serializers.ModelSerializer):
    produto = ProdutosSerializer(read_only=True)

    class Meta:
        model = ItemPedido
        fields = ['id', 'produto', 'quantidade', 'preco_unitario']
