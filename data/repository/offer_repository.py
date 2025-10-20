import json
from domain.repository.offer_repository import IOfferRepository


class OfferRepository(IOfferRepository):

    def get(self) -> any:
        """Carga de datos Bank Offers."""
        try:
            bank_offers = None
            with open('asserts/banck_offers.json', 'r') as f:
                bank_offers = json.load(f)
            return bank_offers
        except FileNotFoundError as e:
            print("Error: No se encontró el archivo banck_offers.json Asegúrate de que los archivos de datos estén en el mismo directorio.")
            exit()