from abc import ABC, abstractmethod

from pandas import DataFrame

class ILoanRepository(ABC):

    @abstractmethod
    def get(self) -> DataFrame:
        pass