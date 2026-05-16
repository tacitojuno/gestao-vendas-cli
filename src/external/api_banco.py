class MercadoPagoSimulado:
    def processar_pagamento(self, valor, forma_pagamento):
        print(f"\n[BANCO_MERCADO_PAGO] Processando pagamento de R${valor:.2f} via {forma_pagamento}...")
        return {"status": "approved", "id_transacao": "123456"}