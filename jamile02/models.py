"""Módulo de modelos de domínio do sistema de e-commerce."""

from abc import ABC, abstractmethod
import re
from typing import List, Optional


class Cliente:
    """Representa um cliente cadastrado na plataforma."""

    def __init__(self, nome: str, email: str, cpf: str) -> None:
        """Inicializa um cliente validando nome, e-mail e CPF."""
        self.nome = nome
        self.email = email
        self.cpf = cpf

    @property
    def nome(self) -> str:
        """Retorna o nome do cliente."""
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise ValueError("O nome do cliente deve ter pelo menos 3 caracteres.")
        self._nome = valor.strip()

    @property
    def email(self) -> str:
        """Retorna o e-mail do cliente."""
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        padrao = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not isinstance(valor, str) or not re.match(padrao, valor.strip()):
            raise ValueError(f"Formato de e-mail inválido: '{valor}'.")
        self._email = valor.strip().lower()

    @property
    def cpf(self) -> str:
        """Retorna o CPF do cliente (apenas dígitos)."""
        return self._cpf

    @cpf.setter
    def cpf(self, valor: str) -> None:
        digitos = re.sub(r"\D", "", str(valor))
        if len(digitos) != 11 or len(set(digitos)) == 1:
            raise ValueError("CPF inválido. Deve conter 11 dígitos numéricos distintos.")
        self._cpf = digitos

    def __str__(self) -> str:
        return f"Cliente: {self.nome} ({self.email})"

    def __repr__(self) -> str:
        return f"Cliente(nome={self.nome!r}, email={self.email!r}, cpf={self.cpf!r})"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Cliente):
            return NotImplemented
        return self.cpf == outro.cpf


class Produto(ABC):
    """Classe abstrata base para todos os produtos comercializáveis."""

    def __init__(self, codigo: str, nome: str, preco_base: float) -> None:
        """Inicializa os atributos comuns de um produto."""
        self.codigo = codigo
        self.nome = nome
        self.preco_base = preco_base

    @property
    def codigo(self) -> str:
        """Retorna o código SKU do produto."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O código do produto não pode ser vazio.")
        self._codigo = valor.strip().upper()

    @property
    def nome(self) -> str:
        """Retorna o nome do produto."""
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ValueError("O nome do produto deve ter ao menos 2 caracteres.")
        self._nome = valor.strip()

    @property
    def preco_base(self) -> float:
        """Retorna o preço base sem taxas ou descontos."""
        return self._preco_base

    @preco_base.setter
    def preco_base(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O preço base deve ser um valor numérico maior que zero.")
        self._preco_base = float(valor)

    @abstractmethod
    def calcular_preco_final(self) -> float:
        """Calcula o preço final do produto conforme suas regras específicas."""

    def __str__(self) -> str:
        return (
            f"[{self.codigo}] {self.nome} - "
            f"Base: R$ {self.preco_base:.2f} | Final: R$ {self.calcular_preco_final():.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(codigo={self.codigo!r}, "
            f"nome={self.nome!r}, preco_base={self.preco_base!r})"
        )

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Produto):
            return NotImplemented
        return self.codigo == outro.codigo

    def __lt__(self, outro: object) -> bool:
        if not isinstance(outro, Produto):
            return NotImplemented
        return self.calcular_preco_final() < outro.calcular_preco_final()


class ProdutoFisico(Produto):
    """Representa um produto tangível sujeito a frete e controle de estoque."""

    def __init__(
        self,
        codigo: str,
        nome: str,
        preco_base: float,
        peso_kg: float,
        estoque: int,
    ) -> None:
        """Inicializa um produto físico invocando o construtor da classe mãe."""
        super().__init__(codigo, nome, preco_base)
        self.peso_kg = peso_kg
        self.estoque = estoque

    @property
    def peso_kg(self) -> float:
        """Retorna o peso em quilogramas."""
        return self._peso_kg

    @peso_kg.setter
    def peso_kg(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O peso do produto físico deve ser maior que zero.")
        self._peso_kg = float(valor)

    @property
    def estoque(self) -> int:
        """Retorna a quantidade disponível em estoque."""
        return self._estoque

    @estoque.setter
    def estoque(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O estoque deve ser um número inteiro não negativo.")
        self._estoque = valor

    def baixar_estoque(self, quantidade: int = 1) -> None:
        """Reduz o estoque após uma venda."""
        if quantidade <= 0 or quantidade > self.estoque:
            raise ValueError(
                f"Estoque insuficiente para '{self.nome}'. Disponível: {self.estoque}."
            )
        self.estoque -= quantidade

    def calcular_preco_final(self) -> float:
        """Soma ao preço base um frete fixo de R$ 15,00 mais R$ 4,50 por kg."""
        frete = 15.00 + (self.peso_kg * 4.50)
        return round(self.preco_base + frete, 2)

    def __str__(self) -> str:
        return (
            f"{super().__str__()} (Físico | Peso: {self.peso_kg:.2f}kg | "
            f"Estoque: {self.estoque})"
        )

    def __repr__(self) -> str:
        return (
            f"ProdutoFisico(codigo={self.codigo!r}, nome={self.nome!r}, "
            f"preco_base={self.preco_base!r}, peso_kg={self.peso_kg!r}, "
            f"estoque={self.estoque!r})"
        )


class ProdutoDigital(Produto):
    """Representa um produto intangível entregue eletronicamente com desconto."""

    def __init__(
        self,
        codigo: str,
        nome: str,
        preco_base: float,
        tamanho_mb: float,
        desconto_percentual: float = 10.0,
    ) -> None:
        """Inicializa um produto digital invocando o construtor da classe mãe."""
        super().__init__(codigo, nome, preco_base)
        self.tamanho_mb = tamanho_mb
        self.desconto_percentual = desconto_percentual

    @property
    def tamanho_mb(self) -> float:
        """Retorna o tamanho do arquivo em megabytes."""
        return self._tamanho_mb

    @tamanho_mb.setter
    def tamanho_mb(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O tamanho do arquivo deve ser maior que zero.")
        self._tamanho_mb = float(valor)

    @property
    def desconto_percentual(self) -> float:
        """Retorna o percentual de desconto promocional."""
        return self._desconto_percentual

    @desconto_percentual.setter
    def desconto_percentual(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or not (0 <= valor <= 90):
            raise ValueError("O desconto percentual deve estar entre 0% e 90%.")
        self._desconto_percentual = float(valor)

    def calcular_preco_final(self) -> float:
        """Aplica o desconto digital sem cobrança de frete."""
        fator = 1 - (self.desconto_percentual / 100.0)
        return round(self.preco_base * fator, 2)

    def __str__(self) -> str:
        return (
            f"{super().__str__()} (Digital | {self.tamanho_mb:.1f}MB | "
            f"Desc: {self.desconto_percentual:.0f}%)"
        )

    def __repr__(self) -> str:
        return (
            f"ProdutoDigital(codigo={self.codigo!r}, nome={self.nome!r}, "
            f"preco_base={self.preco_base!r}, tamanho_mb={self.tamanho_mb!r}, "
            f"desconto_percentual={self.desconto_percentual!r})"
        )


class Pedido:
    """Representa um pedido composto por um cliente e uma lista de produtos."""

    def __init__(
        self,
        numero: int,
        cliente: Cliente,
        itens: Optional[List[Produto]] = None,
    ) -> None:
        """Inicializa um pedido associando cliente e lista segura de itens."""
        self.numero = numero
        self.cliente = cliente
        self._itens: List[Produto] = []
        if itens is not None:
            for item in itens:
                self.adicionar_item(item)

    @property
    def numero(self) -> int:
        """Retorna o número identificador do pedido."""
        return self._numero

    @numero.setter
    def numero(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O número do pedido deve ser um inteiro positivo.")
        self._numero = valor

    @property
    def cliente(self) -> Cliente:
        """Retorna o cliente titular do pedido."""
        return self._cliente

    @cliente.setter
    def cliente(self, valor: Cliente) -> None:
        if not isinstance(valor, Cliente):
            raise TypeError("O titular do pedido deve ser uma instância de Cliente.")
        self._cliente = valor

    @property
    def itens(self) -> List[Produto]:
        """Retorna uma cópia da lista de itens para proteger o encapsulamento."""
        return list(self._itens)

    def adicionar_item(self, produto: Produto) -> None:
        """Adiciona um produto ao pedido e atualiza estoque caso seja físico."""
        if not isinstance(produto, Produto):
            raise TypeError("Apenas instâncias de Produto podem ser adicionadas.")
        if isinstance(produto, ProdutoFisico):
            produto.baixar_estoque(1)
        self._itens.append(produto)

    def calcular_total(self) -> float:
        """Soma polimorficamente o preço final de todos os produtos no pedido."""
        return round(sum(item.calcular_preco_final() for item in self._itens), 2)

    def __str__(self) -> str:
        return (
            f"Pedido #{self.numero} | {self.cliente.nome} | "
            f"Itens: {len(self._itens)} | Total: R$ {self.calcular_total():.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"Pedido(numero={self.numero!r}, cliente={self.cliente!r}, "
            f"itens={self._itens!r})"
        )

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Pedido):
            return NotImplemented
        return self.numero == outro.numero

    def __lt__(self, outro: object) -> bool:
        if not isinstance(outro, Pedido):
            return NotImplemented
        return self.calcular_total() < outro.calcular_total()