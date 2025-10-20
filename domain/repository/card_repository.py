from abc import ABC, abstractmethod

from pandas import DataFrame

class ICardRepository(ABC):

    @abstractmethod
    def get(self) -> DataFrame:
        pass