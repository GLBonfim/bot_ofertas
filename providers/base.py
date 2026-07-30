from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def search(self, keyword):
        pass

    def get_trending_terms(self, limit=20):
        return []