import logging
from domain.entity.initial import Initial

logger = logging.getLogger(__name__)

class FilterData:

    def __init__(self):
        pass

    def buildCase(self, data: Initial):
        """Filtra y prepara todos los datos para un cliente específico."""
        logger.info('start filter data')
        loans_df = data.loans_df
        cards_df = data.cards_df
        cashflow_df = data.cashflow_df
        score_history_df = data.score_history_df
        customer_loans = loans_df[loans_df['customer_id'] == data.customer_id].copy()
        customer_cards = cards_df[cards_df['customer_id'] == data.customer_id].copy()
        customer_cashflow = cashflow_df[cashflow_df['customer_id'] == data.customer_id].iloc[0]
        
        # Obtener el score de crédito más reciente
        customer_scores = score_history_df[score_history_df['customer_id'] == data.customer_id]
        latest_score = customer_scores.sort_values(by='date', ascending=False).iloc[0]['credit_score']

        # Unificar deudas en un solo formato para facilitar los cálculos
        debts = []
        for _, loan in customer_loans.iterrows():
            monthly_rate = float(loan['annual_rate_pct']) / 100 / 12
            if monthly_rate > 0:
                payment = (float(loan['principal']) * monthly_rate * (1 + monthly_rate)**int(loan['remaining_term_months'])) / ((1 + monthly_rate)**int(loan['remaining_term_months']) - 1)
            else:
                payment = float(loan['principal']) / int(loan['remaining_term_months'])

            debts.append({
                'id': loan['loan_id'], 'type': loan['product_type'], 'balance': float(loan['principal']),
                'rate': float(loan['annual_rate_pct']), 'min_payment': payment,
                'days_past_due': int(loan['days_past_due'])
            })

        for _, card in customer_cards.iterrows():
            min_payment = float(card['balance']) * (float(card['min_payment_pct']) / 100)
            debts.append({
                'id': card['card_id'], 'type': 'card', 'balance': float(card['balance']),
                'rate': float(card['annual_rate_pct']), 'min_payment': min_payment,
                'days_past_due': int(card['days_past_due'])
            })

        available_cashflow = float(customer_cashflow['monthly_income_avg']) - float(customer_cashflow['essential_expenses_avg'])
        logger.info('end filter data')
        return debts, available_cashflow, latest_score