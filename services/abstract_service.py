from abc import ABC, abstractmethod


class Service(ABC):
    def __init__(self, model):
        self.model = model

    @abstractmethod
    def create_one(self):
        pass

    def has_entities(self):
        if self.model.query.first():
            return True
        return False