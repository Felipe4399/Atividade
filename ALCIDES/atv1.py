def acao_semaforo(cor: str) -> str:
    acoes = {
        "vermelho": "Pare",
        "amarelo": "Atenção",
        "verde": "Siga"
    }

    return acoes.get(cor, "Cor inválida")


# Testes
assert acao_semaforo("vermelho") == "Pare"
assert acao_semaforo("amarelo") == "Atenção"
assert acao_semaforo("verde") == "Siga"
assert acao_semaforo("azul") == "Cor inválida"

print("Todos os testes passaram!")