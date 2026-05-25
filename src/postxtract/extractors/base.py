from abc import ABC, abstractmethod

from postxtract.models import PostData


class BaseExtractor(ABC):
    platform: str = ""

    @classmethod
    @abstractmethod
    def can_handle(cls, url: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def extract(self, url: str) -> PostData:
        raise NotImplementedError