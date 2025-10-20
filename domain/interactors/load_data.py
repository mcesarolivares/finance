import logging
from domain.entity.initial import Initial, InitialBuilder
from data.repository.loan_repository import LoanRepository
from data.repository.card_repository import CardRepository
from data.repository.score_repository import ScoreRepository
from data.repository.cashflow_repository import CashFlowRepository
from data.repository.offer_repository import OfferRepository

logger = logging.getLogger(__name__)

class LoadData:

    def __init__(self):
        self.loan_repository = LoanRepository()
        self.card_repository = CardRepository()
        self.cash_repository = CashFlowRepository()
        self.score_repository = ScoreRepository()
        self.offer_repository = OfferRepository()

    def buildCase(self, customer_id:str) -> Initial:
        """Carga de datos."""
        logger.info('start load data')
        data = InitialBuilder(customer_id)
        data.add_loans(self.loan_repository.get())
        data.add_cards(self.card_repository.get())
        data.add_cashflow(self.cash_repository.get())
        data.add_score(self.score_repository.get())
        data.add_offers(self.offer_repository.get())
        return data.build()