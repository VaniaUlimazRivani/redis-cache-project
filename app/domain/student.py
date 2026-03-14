from dataclasses import dataclass

@dataclass
class Student:
    nim: str
    name: str
    major: str

    def to_dict(self):
        return {
            "nim": self.nim,
            "name": self.name,
            "major": self.major,
        }
