def aplicar_cupom(codigo_cupom: str, valor_compra: float) -> float:
    codigo = codigo_cupom.upper()

    if codigo == "CUPOM10":
        return 0.10

    elif codigo == "CUPOM25" and valor_compra > 100:
        return 0.25

    elif codigo == "DESCONTOVIP" and valor_compra > 500:
        return 0.35

    return 0.0


# Testes
assert aplicar_cupom("CUPOM10", 50.0) == 0.10
assert aplicar_cupom("cupom10", 50.0) == 0.10

assert aplicar_cupom("CUPOM25", 150.0) == 0.25
assert aplicar_cupom("CUPOM25", 50.0) == 0.0

assert aplicar_cupom("DESCONTOVIP", 600.0) == 0.35
assert aplicar_cupom("DESCONTOVIP", 300.0) == 0.0

assert aplicar_cupom("CUPOM_FALSO", 1000.0) == 0.0

print("Todos os testes passaram!")