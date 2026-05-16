from src.external.api_banco import MercadoPagoSimulado

def test_processar_pagamento():
    api = MercadoPagoSimulado()
    resposta = api.processar_pagamento(100, "PIX")
    assert resposta["status"] == "approved"
    assert "id_transacao" in resposta