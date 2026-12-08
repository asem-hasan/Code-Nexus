from abc import ABC, abstractmethod
from typing import Any

class DataProcessor(ABC):

    def __init__(self) -> None:
        self.process: list[tuple[int, str]] = []
        self.rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
      pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
      pass

    def add_process(self, data: str) -> None:
        self.process.append((self.rank, data))
        self.rank +=1
    
    def output(self) -> tuple[int, str]:
        if not len(self.process):
            raise IndexError("No data to output")
        return self.process.pop(0)



class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            if not len(data):
                return False
            for i in data:
                if isinstance(i, bool):
                    return False
                elif not isinstance(i, (int, float)):
                    return False
            return True
        elif isinstance(data, bool):
                return False
        return isinstance(data, (int, float))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        else:
            if isinstance(data, list):
                for i in data:
                    self.add_process(str(i))
            else:
                self.add_process(str(data))

class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            if not len(data):
                return False
            for i in data:
                if not isinstance(i, str):
                    return False
            return True
        if not data:
            return False
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        else:
            if isinstance(data, list):
                for i in data:
                    self.add_process(i)
            else:
                self.add_process(data)

# p = DataProcessor()
# p1 = NumericProcessor()
# # print(list("fdf"))
# print(p1.validate([1, 2, 34, 3.12, 54, 5, 0.5, True]))
# print(p1.validate([]))
# print(p1.validate(42))
# print(p1.validate(42.5))
# print(p1.validate(True))
# print(p1.validate("42"))

# try:
#     p1.ingest([3,5.4,5,True])   # بدون validate قبل
# except ValueError as error:
#     print("Got exception:", error)

# p1.ingest(4.5)
# p1.ingest([1, 2, 3])

# print(p1.output())   # (0, '1')
# print(p1.output())   # (1, '2')
# print(p1.output())   # (2, '3')
# print(p1.output())   # (3, '4.5')


# p1.ingest(21)
# p1.ingest([32, 42, 64, 84, 128, 168])
# print(p1.output())
# print(p1.output())
# print(p1.output())
# print(p1.output())
# print(p1.output())
# print(p1.output())
# print(p1.output())
# print(p1.output())
# print(p1.ingest('hi'))

txt = TextProcessor()

print(txt.validate(""))         # True
print(txt.validate("Hello"))         # True
print(txt.validate(["Hi", "five"]))  # True
print(txt.validate(42))              # False

txt.ingest(["Hello", "Nexus", "World"])

rank, value = txt.output()
print(f"Text value {rank}: {value}")
rank, value = txt.output()
print(f"Text value {rank}: {value}")
rank, value = txt.output()
print(f"Text value {rank}: {value}")
txt.ingest(["asem", "Nexus", "World"])
rank, value = txt.output()
print(f"Text value {rank}: {value}")
rank, value = txt.output()
print(f"Text value {rank}: {value}")
rank, value = txt.output()
print(f"Text value {rank}: {value}")
# rank, value = txt.output()
# print(f"Text value {rank}: {value}")