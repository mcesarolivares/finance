## Asistente de Reestructuración Financiera (API)

Este proyecto es una aplicación web backend construida en Python que funciona como un asistente de reestructuración financiera para clientes de un banco. La API procesa los datos de deudas de un cliente, calcula diferentes escenarios de pago y utiliza IA generativa para crear un informe personalizado y fácil de entender.

### Características Principales

- Procesamiento de Datos: Carga y procesa información de múltiples fuentes (CSV y JSON) sobre préstamos, tarjetas, flujo de caja y puntaje crediticio de los clientes.

- Análisis de Escenarios: Compara tres estrategias de pago:

  1. Pago Mínimo: Simula el resultado de pagar solo el mínimo requerido.

  2. Plan Optimizado (Método Avalancha): Calcula el ahorro en tiempo e intereses al destinar el flujo de caja disponible a la deuda con la tasa de interés más alta.

  3. Consolidación de Deuda: Verifica si el cliente es elegible para ofertas de consolidación del banco y calcula los beneficios.

- Generación de Informes con IA: Utiliza un modelo de lenguaje avanzado (Azure) para generar un informe explicativo en lenguaje natural, haciendo las recomendaciones financieras accesibles y claras para el cliente. El informe se genera en formato html en la raiz del proyecto

- API RESTful: Expone un endpoint simple para solicitar el análisis de un cliente específico.

### Tecnologías Utilizadas

- Backend: Python

- Framework Web: Flask

- Análisis de Datos: Pandas

- Llamadas a API externa: HTTPX

- IA Generativa: Google Gemini API

### Configuración y Puesta en Marcha

Sigue estos pasos para configurar y ejecutar el proyecto en tu entorno local.

1. Prerrequisitos

   - Python 3.8 o superior.

   - `pip` y `venv` instalados.

2. Clonar y Configurar el Entorno

   `# Clona este repositorio (si aplica)`

   `# git clone <url-del-repositorio>`

   `# cd <nombre-del-directorio>`

   `# 2. Crear un entorno virtual`

   `python -m venv venv`

   `# 3. Activar el entorno virtual`

   `# En macOS/Linux:`

   `source venv/bin/activate`

   `# En Windows:`

   `# venv\Scripts\activate`

3. Instalar Dependencias

   Asegúrate de tener el archivo `requirements.txt` en el mismo directorio.

   `pip install -r requirements.txt`

4. Estructura de Archivos

   Para que la aplicación funcione correctamente, asegúrate de que los siguientes archivos de datos se encuentren en la misma carpeta que app.py:

   - `loans.csv`

   - `cards.csv`

   - `customer_cashflow.csv`

   - `credit_score_history.csv`

   - `payments_history.csv`

   - `banck_offers.json`

## Cómo Ejecutar la Aplicación

Una vez instaladas las dependencias, inicia el servidor de Flask con el siguiente comando:

`python app.py`

El servidor se ejecutará en modo de depuración y estará disponible en
`http://127.0.0.1:5000`

## Uso de la API

La API expone un único endpoint para obtener el análisis de un cliente.

- Endpoint: `GET /analyze/<customer_id>`

Puedes acceder a esta URL desde tu navegador o cualquier cliente API (como Postman o Insomnia).

Ejemplo de Respuesta JSON

La respuesta será un objeto JSON con la siguiente estructura:

{
"analysis_results": {
"consolidation": null,
"minimum_payment": {
"interest": 24068.79,
"months": 150,
"total_paid": 45568.79
},
"optimized_plan": {
"interest": 6342.45,
"months": 45,
"savings_interest": 17726.34,
"savings_months": 105,
"total_paid": 27842.45
},
"principal": 21500.0
},
"customer_id": "CU-001",
"narrative_report": ""
}
