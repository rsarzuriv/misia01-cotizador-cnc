from abc import ABC, abstractmethod
from orden import OrdenCNC


class OrdenRepository(ABC):
    @abstractmethod
    def guardar(self, orden: OrdenCNC, total: float) -> None:
        pass

    @abstractmethod
    def listar(self) -> list:
        pass


class RepositorioMemoria(OrdenRepository):
    def __init__(self):
        self._registros = []

    def guardar(self, orden: OrdenCNC, total: float) -> None:
        self._registros.append({"resumen": orden.resumen(), "total_bs": total})

    def listar(self) -> list:
        return list(self._registros)