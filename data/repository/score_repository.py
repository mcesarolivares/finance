import pandas as pd
from pandas import DataFrame
from domain.repository.score_repository import IScoreHistoryRepository


class ScoreRepository(IScoreHistoryRepository):

    def get(self) -> DataFrame:
        """Carga de datos Score History."""
        try:
            return pd.read_csv('asserts/credit_score_history.csv')
        except FileNotFoundError as e:
            print("Error: No se encontró el archivo credit_score_history.csv Asegúrate de que los archivos de datos estén en el mismo directorio.")
            exit()