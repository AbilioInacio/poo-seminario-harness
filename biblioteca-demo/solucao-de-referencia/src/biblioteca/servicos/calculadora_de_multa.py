from datetime import date
from decimal import Decimal


class CalculadoraDeMulta:
    VALOR_POR_DIA = Decimal("2.00")

    def calcular(self, data_prevista: date, data_devolucao: date) -> Decimal:
        dias_de_atraso = max((data_devolucao - data_prevista).days, 0)
        return self.VALOR_POR_DIA * dias_de_atraso
