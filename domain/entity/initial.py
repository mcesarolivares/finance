
from pandas import DataFrame


class Initial:
    """Objeto de reporte.
    
    Attributes:
        customer_id (str): [customer_id]
        loans_df (DataFrame) : [loans_df]
        cards_df (DataFrame) : [cards_df]
        cashflow_df (DataFrame) : [cashflow_df]
        score_history_df (DataFrame) : [score_history_df]
        bank_offers (DataFrame) : [bank_offers]
    """
    def __init__(self):
        """Constructor."""
        self.customer_id = ""
        self.loans_df = None
        self.cards_df = None
        self.cashflow_df = None
        self.score_history_df = None
        self.bank_offers = None
        

class InitialBuilder:
    """Objeto de reporte.
    
    Attributes:
        initial (Initial): [initial]
    """
    def __init__(self, customer_id:str):
        """Constructor.
    
        Args:
            customer_id (str): [customer_id]
        """
        self.initial = Initial()
        self.initial.customer_id = customer_id

    def add_loans(self, data: DataFrame):
        self.initial.loans_df = data

    def add_cards(self, data: DataFrame):
        self.initial.cards_df = data

    def add_cashflow(self, data: DataFrame):
        self.initial.cashflow_df = data

    def add_score(self, data: DataFrame):
        self.initial.score_history_df = data

    def add_offers(self, data: any):
        self.initial.bank_offers = data

    def build(self) -> Initial:
        return self.initial