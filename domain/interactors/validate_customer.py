from flask import jsonify

from domain.entity.initial import Initial


class ValidateCustomer:

    def __init__(self):
        pass

    def buildCase(self, data:Initial):
        """Validar datos de cliente."""
        if data.customer_id not in data.loans_df['customer_id'].unique() and \
           data.customer_id not in data.cards_df['customer_id'].unique():
            return data.customer_id
        else:
            return None