import pandas as pd
from pandas import DataFrame
from domain.repository.card_repository import ICardRepository


class CardRepository(ICardRepository):

    def get(self) -> DataFrame:
        """Carga de datos Card."""
        try:
            return pd.read_csv('asserts/cards.csv')
        except FileNotFoundError as e:
            print("Error: No se encontró el archivo cards.csv Asegúrate de que los archivos de datos estén en el mismo directorio.")
            exit()