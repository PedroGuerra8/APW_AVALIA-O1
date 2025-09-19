from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .usuarios import CustomUserManager
from django.utils import timezone

# Seu modelo customizado de usuário
class Usuario(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=11, unique=True)
    numero = models.CharField(max_length=15)
    rua = models.CharField(max_length=100)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nome', 'cpf', 'numero', 'rua', 'bairro', 'cidade', 'estado']

    objects = CustomUserManager()

    def __str__(self):
        return self.email

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produtos(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.TextField(null=True, blank=True)
    nota = models.IntegerField(null=True, blank=True)
    chave_categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

class Pecas(models.Model):
    nome = models.CharField(max_length=100)
    comprimento = models.DecimalField(max_digits=5, decimal_places=2)
    largura = models.DecimalField(max_digits=5, decimal_places=2)
    peso = models.DecimalField(max_digits=4, decimal_places=2)
    chave_produto = models.ForeignKey(Produtos, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

# Novo modelo Carrinho (1 por usuário)
class Carrinho(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Carrinho de {self.usuario.email}"

# Itens do carrinho (vários produtos e quantidades)
class ItemCarrinho(models.Model):
    carrinho = models.ForeignKey(Carrinho, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.quantidade * self.produto.preco

    def __str__(self):
        return f"{self.quantidade} x {self.produto.nome}"

class Pedido(models.Model):
    data = models.DateField(default=timezone.now)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    valor_desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    forma_pagamento = models.CharField(max_length=50)
    status = models.CharField(max_length=50)
    codigo_rastreio = models.CharField(max_length=100)
    chave_usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)

    def __str__(self):
        return f'Pedido {self.id} - {self.chave_usuario.email}'

# Itens do pedido, relacionados ao pedido e produto
class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField()
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def subtotal(self):
        return self.quantidade * self.preco_unitario

    def __str__(self):
        return f"{self.quantidade} x {self.produto.nome} (Pedido {self.pedido.id})"

class CartaoCredito(models.Model):
    numero = models.CharField(max_length=16)
    nome = models.CharField(max_length=100)
    data_validade = models.DateField()
    codigo = models.CharField(max_length=4)
    chave_usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)

    def __str__(self):
        return f'Cartão {self.numero} - {self.nome}'

class Devolucao(models.Model):
    motivo = models.CharField(max_length=200)
    data = models.DateField()
    chave_produto = models.ForeignKey(Produtos, on_delete=models.CASCADE)
    chave_pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)

    def __str__(self):
        return self.motivo
