import httpx
import logging

logger = logging.getLogger(__name__)

class AzureIa:

    def __init__(self):
        pass

    async def buildCase(self, payload):
        api_url = "https://cesar-mgybeaoj-eastus2.cognitiveservices.azure.com/openai/deployments/o4-mini/chat/completions?api-version=2025-01-01-preview"
        api_key = ""

        try:
            async with httpx.AsyncClient() as client:
                data = {
                    "messages": [
                        {
                            "role":"user",
                            "content": payload
                        }
                    ],
                    "max_completion_tokens":4000,
                    "model": "o4-mini"
                }
                headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
                response = await client.post(api_url, json=data, timeout=30, headers=headers)
                response.raise_for_status()
                result = response.json()
                #result = {'choices': [{'content_filter_results': {'hate': {'filtered': False, 'severity': 'safe'}, 'protected_material_code': {'filtered': False, 'detected': False}, 'protected_material_text': {'filtered': False, 'detected': False}, 'self_harm': {'filtered': False, 'severity': 'safe'}, 'sexual': {'filtered': False, 'severity': 'safe'}, 'violence': {'filtered': False, 'severity': 'safe'}}, 'finish_reason': 'stop', 'index': 0, 'logprobs': None, 'message': {'annotations': [], 'content': '<html>\n<head>\n  <meta charset="UTF-8">\n  <title>Informe de Opciones de Pago – Cliente CU-002</title>\n</head>\n<body>\n  <h1>Informe de Opciones de Pago para Cliente CU-002</h1>\n  <p>Estimado cliente,</p>\n  <p>Hemos analizado su deuda principal de <strong>$6,200.00</strong> y le presentamos tres escenarios para saldarla. A continuación encontrará una explicación clara de cada opción, sus beneficios en tiempo y dinero, y nuestra recomendación final.</p>\n  \n  <h2>1. Escenario “Pago Mínimo”</h2>\n  <ul>\n    <li>Tiempo necesario: <strong>55 meses</strong></li>\n    <li>Intereses totales: <strong>$3,433.56</strong></li>\n  </ul>\n  <p>Este es el plan más largo y con el mayor costo en intereses. Aunque la cuota mensual sea más baja, termina pagando mucho más y tarda casi cinco años en terminar la deuda.</p>\n  \n  <h2>2. Escenario “Plan Optimizado (Avalancha)”</h2>\n  <ul>\n    <li>Tiempo necesario: <strong>9 meses</strong></li>\n    <li>Intereses totales: <strong>$850.12</strong></li>\n    <li>Ahorro en intereses vs. pago mínimo: <strong>$2,583.44</strong></li>\n    <li>Ahorro en tiempo vs. pago mínimo: <strong>46 meses</strong></li>\n  </ul>\n  <p>Con este plan centramos los pagos en la deuda con mayor interés primero. Usted pagaría mucho menos en intereses y saldaría su deuda en menos de un año. El único reto es que la cuota mensual es mayor.</p>\n  \n  <h2>3. Escenario “Consolidación de Deuda (Oferta OF-CONSO-24M)”</h2>\n  <ul>\n    <li>Nuevo pago mensual: <strong>$61.02</strong></li>\n    <li>Tiempo necesario: <strong>24 meses</strong></li>\n    <li>Intereses totales: <strong>$264.39</strong></li>\n    <li>Ahorro en intereses vs. pago mínimo: <strong>$3,169.17</strong></li>\n  </ul>\n  <p>Consolidando todo en una sola línea de crédito a tasa más baja, obtiene la cuota más cómoda y paga poquísimos intereses. Termina su deuda en dos años con un desembolso fijo mensual muy accesible.</p>\n  \n  <h2>Recomendación</h2>\n  <p>Las tres opciones son válidas, pero recomendamos la <strong>Consolidación de Deuda (OF-CONSO-24M)</strong> si prefiere un pago mensual bajo, tranquilidad y el <strong>mayor ahorro en intereses</strong> (más de $3,100 comparado con el pago mínimo). Si su prioridad es salir de deudas lo antes posible y puede asumir un pago mensual más alto, el <strong>Plan Optimizado (Avalancha)</strong> le quita la deuda en 9 meses y le ahorra más de $2,500 en intereses.</p>\n  <p>Quedamos a su disposición para ajustar la opción que mejor se adapte a su presupuesto y metas. ¡Estamos aquí para ayudarle a lograr la libertad financiera!</p>\n  <p>Atentamente,</p>\n  <p><strong>Su equipo de Asesores Financieros</strong></p>\n</body>\n</html>', 'refusal': None, 'role': 'assistant'}}], 'created': 1760918793, 'id': 'chatcmpl-CSXhxj4Jpmv3mKxNG1OMWFYX40s7r', 'model': 'o4-mini-2025-04-16', 'object': 'chat.completion', 'prompt_filter_results': [{'prompt_index': 0, 'content_filter_results': {'hate': {'filtered': False, 'severity': 'safe'}, 'jailbreak': {'filtered': False, 'detected': False}, 'self_harm': {'filtered': False, 'severity': 'safe'}, 'sexual': {'filtered': False, 'severity': 'safe'}, 'violence': {'filtered': False, 'severity': 'safe'}}}], 'system_fingerprint': None, 'usage': {'completion_tokens': 1707, 'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 896, 'rejected_prediction_tokens': 0}, 'prompt_tokens': 324, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}, 'total_tokens': 2031}}
                text = result['choices'][0]['message']['content']
                return text
        except httpx.RequestError as e:
            print(f"Error en la llamada a la API de Gemini: {e}")
            return "Tuvimos un problema al generar tu informe personalizado. Por favor, intenta de nuevo más tarde."
        except Exception as e:
            print(f"Error inesperado al procesar la respuesta de la API: {e}")
            return "No se pudo procesar la respuesta del servicio de IA."