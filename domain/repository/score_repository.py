from abc import ABC, abstractmethod

from pandas import DataFrame

class IScoreHistoryRepository(ABC):

    @abstractmethod
    def get(self) -> DataFrame:
        pass