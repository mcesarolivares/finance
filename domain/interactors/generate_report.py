import logging
from domain.entity.Report import Report

logger = logging.getLogger(__name__)

class GenerateReport:

    def __init__(self):
        pass

    def buildCase(self, entity: Report) -> None:
        """Generar informe en formato html."""
        logger.info("start generart report")
        with open(f'planfinanciero_{entity.customer}.html', 'w', encoding='utf-8') as f:
            f.write(entity.content_html)
        return None