from abc import ABC, abstractmethod

# ---------- Communication Interface ----------
class CommsInterface(ABC):
    @abstractmethod
    async def read_bit(self, tag) -> bool:
        pass

    @abstractmethod
    async def write_bit(self, tag, writeVal) -> None:
        pass

    @abstractmethod
    async def read_array_bit(self, tag) -> bool:
        pass

    @abstractmethod
    async def write_array_bit(self, tag, writeVal) -> None:
        pass

    @abstractmethod
    async def read_int(self, nodeid) -> int:
        pass

    @abstractmethod
    async def write_int(self, nodeid, writeVal) -> None:
        pass

    @abstractmethod
    async def read_array_int(self, nodeid, index) -> int:
        pass

    @abstractmethod
    async def write_array_int(self, nodeid, arrayIndex, writeVal) -> None:
        pass