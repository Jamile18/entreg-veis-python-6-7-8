# Sistema de Gestão de E-Commerce (POO em Python)

Sistema orientado a objetos desenvolvido para gerenciar clientes, catálogo de produtos (físicos e digitais) e processamento de pedidos, aplicando pilares de Programação Orientada a Objetos em Python.

## Diagrama de Classes

```mermaid
classDiagram
    class Cliente {
        -str _nome
        -str _email
        -str _cpf
        +nome() str
        +email() str
        +cpf() str
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
    }

    class Produto {
        <<abstract>>
        -str _codigo
        -str _nome
        -float _preco_base
        +codigo() str
        +nome() str
        +preco_base() float
        +calcular_preco_final()* float
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
        +__lt__(outro) bool
    }

    class ProdutoFisico {
        -float _peso_kg
        -int _estoque
        +peso_kg() float
        +estoque() int
        +baixar_estoque(quantidade: int) None
        +calcular_preco_final() float
    }

    class ProdutoDigital {
        -float _tamanho_mb
        -float _desconto_percentual
        +tamanho_mb() float
        +desconto_percentual() float
        +calcular_preco_final() float
    }

    class Pedido {
        -int _numero
        -Cliente _cliente
        -List~Produto~ _itens
        +numero() int
        +cliente() Cliente
        +itens() List~Produto~
        +adicionar_item(produto: Produto) None
        +calcular_total() float
        +__str__() str
        +__repr__() str
        +__eq__(outro) bool
        +__lt__(outro) bool
    }

    Produto <|-- ProdutoFisico : herda (é um)
    Produto <|-- ProdutoDigital : herda (é um)
    Pedido o-- Cliente : composição (tem um)
    Pedido o-- Produto : composição (contém)