import logging

from domain.entity.initial import Initial
from domain.interactors.filter_data import FilterData
from domain.interactors.simulate_payment import SimulatePayment

logger = logging.getLogger(__name__)

class CalculateScenaries:

    def __init__(self):
        self.filter_data = FilterData()
        self.simulate_payment = SimulatePayment()

    def buildCase(self, data:Initial):
        """Calcula los tres escenarios para un cliente."""
        logger.info('start calculate scenarios')
        debts, available_cashflow, credit_score = self.filter_data.buildCase(data)
        total_principal = sum(d['balance'] for d in debts)

        # Escenario 1: Pago Mínimo
        min_pay_months, min_pay_interest = self.simulate_payment.buildCase(debts, lambda d: None)
        
        # Escenario 2: Plan Optimizado (Método Avalancha)
        extra_cash = available_cashflow - sum(d['min_payment'] for d in debts)
        
        def avalanche_strategy(current_debts):
            if extra_cash > 0:
                sorted_debts = sorted([d for d in current_debts if d['balance'] > 0], key=lambda x: x['rate'], reverse=True)
                if sorted_debts:
                    sorted_debts[0]['balance'] -= extra_cash

        optimized_months, optimized_interest = self.simulate_payment.buildCase(debts, avalanche_strategy)

        # Escenario 3: Consolidación de Deuda
        best_consolidation_offer = None
        for offer in data.bank_offers:
            eligible_debts = [d for d in debts if d['type'] in offer['product_types_eligible']]
            total_eligible_balance = sum(d['balance'] for d in eligible_debts)
            
            has_active_late_payment = any(d['days_past_due'] > 0 for d in debts)
            has_severe_late_payment = any(d['days_past_due'] > 30 for d in debts)

            condition_met = True
            if "sin mora activa" in offer['conditions'] and has_active_late_payment: condition_met = False
            if ">30 días" in offer['conditions'] and has_severe_late_payment: condition_met = False
            if "Score >" in offer['conditions']:
                required_score = int(offer['conditions'].split('>')[1].strip())
                if credit_score <= required_score: condition_met = False
            
            if condition_met and total_eligible_balance <= offer['max_consolidated_balance'] and total_eligible_balance > 0:
                new_rate = offer['new_rate_pct'] / 100 / 12
                term = offer['max_term_months']
                consolidated_payment = (total_eligible_balance * new_rate * (1 + new_rate)**term) / ((1 + new_rate)**term - 1)
                
                if consolidated_payment < available_cashflow:
                    total_paid = consolidated_payment * term
                    interest_paid = total_paid - total_eligible_balance
                    best_consolidation_offer = {
                        'offer_id': offer['offer_id'], 'months': term, 'interest': interest_paid,
                        'monthly_payment': consolidated_payment
                    }
                    break
        logger.info('end calculate scenarios')
        return {
            'principal': total_principal,
            'minimum_payment': {
                'months': min_pay_months, 'interest': min_pay_interest,
                'total_paid': total_principal + min_pay_interest
            },
            'optimized_plan': {
                'months': optimized_months, 'interest': optimized_interest,
                'total_paid': total_principal + optimized_interest,
                'savings_interest': min_pay_interest - optimized_interest,
                'savings_months': min_pay_months - optimized_months
            },
            'consolidation': best_consolidation_offer
        }