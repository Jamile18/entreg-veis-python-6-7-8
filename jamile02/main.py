"""Script principal para demonstração e validação das regras de POO."""

from models import Cliente, Pedido, Produto, ProdutoDigital, ProdutoFisico


def executar_demonstracao() -> None:
    """Cria instâncias, demonstra polimorfismo, dunder methods e exceções."""
    print("=== 1. INSTANCIAÇÃO DE OBJETOS (11 INSTÂNCIAS VÁLIDAS) ===\n")

    # 3 Clientes
    c1 = Cliente("Ana Beatriz Silva", "ana.silva@email.com", "123.456.789-01")
    c2 = Cliente("Carlos Eduardo Lima", "carlos.lima@empresa.org", "987.654.321-00")
    c3 = Cliente("Mariana Costa", "mari.costa@provedor.net", "456.123.789-99")

    # 3 Produtos Físicos
    p1 = ProdutoFisico("FIS-001", "Teclado Mecânico RGB", 350.00, peso_kg=1.2, estoque=10)
    p2 = ProdutoFisico("FIS-002", "Monitor Ultrawide 29\"", 1400.00, peso_kg=6.5, estoque=4)
    p3 = ProdutoFisico("FIS-003", "Mouse Vertical Ergonômico", 180.00, peso_kg=0.3, estoque=15)

    # 3 Produtos Digitais
    p4 = ProdutoDigital("DIG-101", "Curso Python Orientado a Objetos", 200.00, tamanho_mb=1540.0, desconto_percentual=15.0)
    p5 = ProdutoDigital("DIG-102", "E-book Arquitetura Limpa", 90.00, tamanho_mb=28.5, desconto_percentual=10.0)
    p6 = ProdutoDigital("DIG-103", "Licença IDE Pro Anual", 500.00, tamanho_mb=850.0, desconto_percentual=20.0)

    # 2 Pedidos (Composição: Pedido contém Cliente e lista de Produtos)
    pedido1 = Pedido(1001, c1, [p1, p4, p5])
    pedido2 = Pedido(1002, c2)
    pedido2.adicionar_item(p2)
    pedido2.adicionar_item(p3)
    pedido2.adicionar_item(p6)

    for entidade in [c1, c2, c3, pedido1, pedido2]:
        print(entidade)

    print("\n=== 2. DEMONSTRAÇÃO DE POLIMORFISMO ===\n")
    catalogo: list[Produto] = [p1, p2, p3, p4, p5, p6]
    for produto in catalogo:
        # A mesma chamada calcular_preco_final() executa lógicas distintas
        print(f"{produto}  --> Preço cobrado: R$ {produto.calcular_preco_final():.2f}")

    print("\n=== 3. MÉTODOS ESPECIAIS (__repr__, __eq__, __lt__) ===\n")
    print("Representação técnica (__repr__):", repr(p1))
    print("Produtos ordenados por preço final (__lt__):")
    for prod_ordenado in sorted(catalogo):
        print(f"  - {prod_ordenado.nome}: R$ {prod_ordenado.calcular_preco_final():.2f}")

    cliente_duplicado = Cliente("Ana B. Silva", "outro@email.com", "12345678901")
    print(f"Mesmo CPF resulta em igualdade (__eq__)? {c1 == cliente_duplicado}")
    print(f"Pedido 1 é mais barato que Pedido 2 (__lt__)? {pedido1 < pedido2}")

    print("\n=== 4. TRATAMENTO DE EXCEÇÕES E ENCAPSULAMENTO (@property) ===\n")

    testes_invalidos = [
        ("E-mail malformado", lambda: Cliente("João", "email_invalido.com", "11122233344")),
        ("CPF com dígitos repetidos", lambda: Cliente("João", "joao@teste.com", "111.111.111-11")),
        ("Produto com preço negativo", lambda: ProdutoFisico("ERR-1", "Cabo", -25.0, 0.2, 5)),
        ("Estoque negativo via setter", lambda: setattr(p1, "estoque", -3)),
        ("Desconto acima de 90%", lambda: ProdutoDigital("ERR-2", "PDF", 50.0, 10.0, 95.0)),
        ("Instanciar classe abstrata", lambda: Produto("ABS-1", "Genérico", 100.0)),  # type: ignore
    ]

    for descricao, operacao in testes_invalidos:
        try:
            operacao()
        except (ValueError, TypeError) as erro:
            print(f"[BLOQUEADO - {descricao}]: {erro}")


if __name__ == "__main__":
    executar_demonstracao()