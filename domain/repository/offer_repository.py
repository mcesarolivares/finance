from abc import ABC, abstractmethod

class IOfferRepository(ABC):

    @abstractmethod
    def get(self) -> any:
        pass