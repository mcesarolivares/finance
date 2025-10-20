import pandas as pd
from pandas import DataFrame
from domain.repository.loan_repository import ILoanRepository


class LoanRepository(ILoanRepository):

    def get(self) -> DataFrame:
        """Carga de datos Loan."""
        try:
            return pd.read_csv('asserts/loans.csv')
        except FileNotFoundError as e:
            print("Error: No se encontró el archivo loan.csv Asegúrate de que los archivos de datos estén en el mismo directorio.")
            exit()