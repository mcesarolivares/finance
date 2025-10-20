from flask import Flask, jsonify
import logging

from domain.entity.Report import ReportBuilder

from domain.interactors.apply_ia import ApplyIa
from domain.interactors.calculate_scenaries import CalculateScenaries
from domain.interactors.generate_report import GenerateReport
from domain.interactors.load_data import LoadData
from domain.interactors.validate_customer import ValidateCustomer

app = Flask(__name__)
logger = logging.getLogger(__name__)

apply_ia = ApplyIa()
generate = GenerateReport()
load_data = LoadData()
validate = ValidateCustomer()
calculate_scenarios = CalculateScenaries()

class ApiRest:

    @app.route('/analyze/<customer_id>', methods=['GET'])
    async def analyze_customer(customer_id):
        """Endpoint principal de la API que ahora es asíncrono."""
        try:
            data = load_data.buildCase(customer_id)
            if validate.buildCase(data) != None:
                return jsonify({"error": "Cliente no encontrado"}), 404

            results = calculate_scenarios.buildCase(data)
            
            report = await apply_ia.buildCase(customer_id, results)
            builderReport = ReportBuilder(customer_id)
            builderReport.add_html(report)        
            generate.buildCase(builderReport.build())
            
            return jsonify({
                'customer_id': customer_id,
                'analysis_results': results,
                'narrative_report': report
            })

        except Exception as e:
            return jsonify({"error": "Ocurrió un error al procesar la solicitud.", "details": str(e)}), 500
