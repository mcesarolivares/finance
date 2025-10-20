import pandas as pd
from pandas import DataFrame
from domain.repository.cashflow_repository import ICashFlowRepository


class CashFlowRepository(ICashFlowRepository):

    def get(self) -> DataFrame:
        """Carga de datos Cash Flow."""
        try:
            return pd.read_csv('asserts/customer_cashflow.csv')
        except FileNotFoundError as e:
            print("Error: No se encontró el archivo customer_cashflow.csv Asegúrate de que los archivos de datos estén en el mismo directorio.")
            exit()