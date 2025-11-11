
from typing import Optional
from pydantic.dataclasses import dataclass

@dataclass
class MakeModel:
    """
    Schema representing a single vehicle make–model hierarchy entry.

    This class defines the structure of a vehicle registry index document,
    used to index and search vehicle information by make and model.

    Example document:
        {
            "make": "Ford",
            "models": ["F-150", "Focus", "Escape"]
        }
    """
    make: str
    models: Optional[list[str]]= None