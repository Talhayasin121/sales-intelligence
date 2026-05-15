from abc import ABC, abstractmethod


class BaseAgent(ABC):
    name: str
    system_prompt: str

    @abstractmethod
    def run(self, input_data: dict) -> dict: ...
