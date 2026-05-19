def calcular_bonus(salario_base: float, avaliacao: str) -> float:
    if salario_base < 0:
        return 0.0

    bonus_percentuais = {
        "Excelente": 0.20,
        "Bom": 0.10,
        "Regular": 0.02
    }

    return salario_base * bonus_percentuais.get(avaliacao, 0.0)


# Testes
assert calcular_bonus(1000, "Excelente") == 200.0
assert calcular_bonus(1000, "Bom") == 100.0
assert calcular_bonus(1000, "Regular") == 20.0
assert calcular_bonus(1000, "Ruim") == 0.0
assert calcular_bonus(1000, "Mais ou Menos") == 0.0
assert calcular_bonus(-1000, "Excelente") == 0.0

print("Todos os testes passaram!")