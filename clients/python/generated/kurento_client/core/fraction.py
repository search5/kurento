# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class Fraction:
    """Type that represents a fraction of an integer numerator over an integer denominator"""

    def __init__(self, numerator: int, denominator: int) -> None:
        self.numerator: int = numerator
        self.denominator: int = denominator

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['numerator'] = self.numerator
        result['denominator'] = self.denominator
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Fraction:
        return cls(
            numerator=data.get('numerator'),
            denominator=data.get('denominator')
        )

