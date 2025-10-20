import logging

logger = logging.getLogger(__name__)

class SimulatePayment:

    def __init__(self):
        pass

    def buildCase(self, debts, extra_payment_strategy):
        """Simulador genérico de pago de deudas mes a mes."""
        logger.info('start simulate')
        local_debts = [d.copy() for d in debts]
        months = 0
        total_interest_paid = 0
        
        while any(d['balance'] > 0 for d in local_debts):
            months += 1
            monthly_interest = 0
            for debt in local_debts:
                if debt['balance'] > 0:
                    interest = (debt['balance'] * debt['rate'] / 100) / 12
                    monthly_interest += interest
                    principal_paid = debt['min_payment'] - interest
                    if principal_paid < 0: principal_paid = 0
                    debt['balance'] -= principal_paid
                    if debt['balance'] < 0: debt['balance'] = 0

            total_interest_paid += monthly_interest
            extra_payment_strategy(local_debts)

            if months > 1200: return float('inf'), float('inf')

        logger.info('end simulate')
        return months, total_interest_paid