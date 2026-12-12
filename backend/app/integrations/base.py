from abc import ABC, abstractmethod
class ProviderAdapter(ABC):
    @abstractmethod
    def get_resources(self): pass
    @abstractmethod
    def get_costs(self): pass
    @abstractmethod
    def get_usage(self): pass
    @abstractmethod
    def get_health(self): pass
    @abstractmethod
    def get_metadata(self): pass
