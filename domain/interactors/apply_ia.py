import httpx
import asyncio

from domain.interactors.ia.azure_ia import AzureIa
from domain.interactors.ia.gemini_ia import GeminiIa

class ApplyIa:

    def __init__(self):
        self.gemini_ia = GeminiIa()
        self.azure_ia = AzureIa()

    async def buildCase(self, customer_id, results):
        """Genera un informe explicativo llamando a la API de IA generativa."""
        # Construir el prompt con los datos del análisis
        prompt_data = f"Cliente: {customer_id}\nDeuda Principal Total: ${results['principal']:,.2f}\n\n"
        
        # Escenario 1
        min_p = results['minimum_payment']
        prompt_data += (
            f"1. Escenario 'Pago Mínimo':\n"
            f"   - Tiempo para pagar: {min_p['months']} meses.\n"
            f"   - Intereses totales: ${min_p['interest']:,.2f}\n\n"
        )

        # Escenario 2
        opt_p = results['optimized_plan']
        prompt_data += (
            f"2. Escenario 'Plan Optimizado (Avalancha)':\n"
            f"   - Tiempo para pagar: {opt_p['months']} meses.\n"
            f"   - Intereses totales: ${opt_p['interest']:,.2f}\n"
            f"   - Ahorro en intereses vs Mínimo: ${opt_p['savings_interest']:,.2f}\n"
            f"   - Ahorro en tiempo vs Mínimo: {opt_p['savings_months']} meses.\n\n"
        )

        # Escenario 3
        con_p = results['consolidation']
        if con_p:
            savings_interest = min_p['interest'] - con_p['interest']
            prompt_data += (
                f"3. Escenario 'Consolidación de Deuda (Oferta {con_p['offer_id']})':\n"
                f"   - Nuevo pago mensual: ${con_p['monthly_payment']:,.2f}\n"
                f"   - Tiempo para pagar: {con_p['months']} meses.\n"
                f"   - Intereses totales: ${con_p['interest']:,.2f}\n"
                f"   - Ahorro en intereses vs Mínimo: ${savings_interest:,.2f}\n\n"
            )
        else:
            prompt_data += "3. Escenario 'Consolidación de Deuda': No hay oferta elegible.\n\n"

        system_prompt = (
            "Actúa como un asesor financiero amigable y experto de un banco. Tu objetivo es explicarle a un cliente, "
            "en un lenguaje sencillo, claro y alentador, los resultados de un análisis de sus deudas. "
            "Evita la jerga financiera compleja. Céntrate en los beneficios claros: ahorro de dinero y tiempo. "
            "Estructura el informe con un saludo, una explicación de cada escenario, y una recomendación final."
            "El informe debe ser en formato HTML"
        )
        
        user_prompt = f"Basado en los siguientes datos, genera un informe explicativo para el cliente. Compara los escenarios y dale una recomendación clara.\n\nDatos:\n{prompt_data}"

        payload = {
            "contents": [{"parts": [{"text": user_prompt}]}],
            "systemInstruction": {"parts": [{"text": system_prompt}]}
        }

        #return await self.gemini_ia.buildCase(payload)
        return await self.azure_ia.buildCase(user_prompt+system_prompt)