from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render
from random import randint
from datetime import date

from .serializers import *
from .models import *

# ViewSets para os modelos principais
class UsuarioViewSet(ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = CustomUserSerializer

class CategoriaViewSet(ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class ProdutosViewSet(ModelViewSet):
    queryset = Produtos.objects.all()
    serializer_class = ProdutosSerializer

class PecasViewSet(ModelViewSet):
    queryset = Pecas.objects.all()
    serializer_class = PecasSerializer

class PedidoViewSet(ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer

class CartaoCreditoViewSet(ModelViewSet):
    queryset = CartaoCredito.objects.all()
    serializer_class = CartaoCreditoSerializer

class DevolucaoViewSet(ModelViewSet):
    queryset = Devolucao.objects.all()
    serializer_class = DevolucaoSerializer

# View pública para listar produtos (template HTML)
def lista_produtos(request):
    produtos = Produtos.objects.all()
    return render(request, 'produtos.html', {'produtos': produtos})

# API para adicionar produto ao carrinho
class AdicionarAoCarrinho(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        usuario = request.user
        produto_id = request.data.get('produto_id')
        quantidade = int(request.data.get('quantidade', 1))  # Garante int

        if quantidade < 1:
            return Response({'error': 'Quantidade deve ser pelo menos 1'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            produto = Produtos.objects.get(id=produto_id)
        except Produtos.DoesNotExist:
            return Response({'error': 'Produto não encontrado'}, status=status.HTTP_404_NOT_FOUND)

        carrinho, _ = Carrinho.objects.get_or_create(usuario=usuario)
        item, criado_item = ItemCarrinho.objects.get_or_create(carrinho=carrinho, produto=produto)

        if not criado_item:
            item.quantidade += quantidade
        else:
            item.quantidade = quantidade
        item.save()

        return Response({'message': f'{produto.nome} adicionado ao carrinho com quantidade {item.quantidade}.'}, status=status.HTTP_200_OK)

# API para visualizar itens do carrinho
class VerCarrinho(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        usuario = request.user
        try:
            carrinho = Carrinho.objects.get(usuario=usuario)
        except Carrinho.DoesNotExist:
            return Response({'itens': []}, status=status.HTTP_200_OK)

        itens = carrinho.itens.all()
        serializer = ItemCarrinhoSerializer(itens, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

# API para finalizar pedido com itens do carrinho
class FinalizarPedido(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        usuario = request.user
        forma_pagamento = request.data.get('forma_pagamento')
        valor_desconto = request.data.get('valor_desconto', 0)

        if not forma_pagamento:
            return Response({'error': 'Forma de pagamento é obrigatória.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            valor_desconto = float(valor_desconto)
            if valor_desconto < 0:
                raise ValueError
        except (ValueError, TypeError):
            return Response({'error': 'Valor de desconto inválido.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            carrinho = Carrinho.objects.get(usuario=usuario)
            itens_carrinho = carrinho.itens.all()
            if not itens_carrinho.exists():
                return Response({'error': 'Carrinho vazio'}, status=status.HTTP_400_BAD_REQUEST)
        except Carrinho.DoesNotExist:
            return Response({'error': 'Carrinho não encontrado'}, status=status.HTTP_404_NOT_FOUND)

        valor_total = sum(item.quantidade * item.produto.preco for item in itens_carrinho)
        valor_total_com_desconto = max(valor_total - valor_desconto, 0)  # evita valor negativo

        pedido = Pedido.objects.create(
            data=date.today(),
            valor_total=valor_total_com_desconto,
            valor_desconto=valor_desconto,
            forma_pagamento=forma_pagamento,
            status='Pendente',
            codigo_rastreio=f'R{randint(100000, 999999)}',
            chave_usuario=usuario
        )

        # Criar itens do pedido com base nos itens do carrinho
        for item in itens_carrinho:
            ItemPedido.objects.create(
                pedido=pedido,
                produto=item.produto,
                quantidade=item.quantidade,
                preco_unitario=item.produto.preco
            )

        # Limpar carrinho após finalizar pedido
        itens_carrinho.delete()

        serializer = PedidoSerializer(pedido)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
