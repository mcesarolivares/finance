
class Report:
    """Objeto de reporte.
    
    Attributes:
        customer (str): [customer]
        content_html (str) : [content_html]
    """
    def __init__(self):
        """Constructor."""
        self.customer = ""
        self.content_html = ""


class ReportBuilder:
    """Objeto de reporte.
    
    Attributes:
        report (Report): [report]
    """

    def __init__(self, customer_id):
        """Constructor.
    
        Args:
            customer_id (str): [customer_id]
        """
        self.report = Report()
        self.report.customer = customer_id

    def add_html(self, html:str) -> None:
        self.report.content_html = html

    def build(self) -> Report:
        return self.report
    