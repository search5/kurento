# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class RembParams:
    """Defines values for parameters of congestion control"""

    def __init__(self, packets_recv_interval_top: Optional[int] = None, exponential_factor: Optional[float] = None, lineal_factor_min: Optional[int] = None, lineal_factor_grade: Optional[float] = None, decrement_factor: Optional[float] = None, threshold_factor: Optional[float] = None, up_losses: Optional[int] = None, remb_on_connect: Optional[int] = None) -> None:
        self.packets_recv_interval_top: Optional[int] = packets_recv_interval_top
        self.exponential_factor: Optional[float] = exponential_factor
        self.lineal_factor_min: Optional[int] = lineal_factor_min
        self.lineal_factor_grade: Optional[float] = lineal_factor_grade
        self.decrement_factor: Optional[float] = decrement_factor
        self.threshold_factor: Optional[float] = threshold_factor
        self.up_losses: Optional[int] = up_losses
        self.remb_on_connect: Optional[int] = remb_on_connect

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        if self.packets_recv_interval_top is not None:
            result['packetsRecvIntervalTop'] = self.packets_recv_interval_top
        if self.exponential_factor is not None:
            result['exponentialFactor'] = self.exponential_factor
        if self.lineal_factor_min is not None:
            result['linealFactorMin'] = self.lineal_factor_min
        if self.lineal_factor_grade is not None:
            result['linealFactorGrade'] = self.lineal_factor_grade
        if self.decrement_factor is not None:
            result['decrementFactor'] = self.decrement_factor
        if self.threshold_factor is not None:
            result['thresholdFactor'] = self.threshold_factor
        if self.up_losses is not None:
            result['upLosses'] = self.up_losses
        if self.remb_on_connect is not None:
            result['rembOnConnect'] = self.remb_on_connect
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RembParams:
        return cls(
            packets_recv_interval_top=data.get('packetsRecvIntervalTop'),
            exponential_factor=data.get('exponentialFactor'),
            lineal_factor_min=data.get('linealFactorMin'),
            lineal_factor_grade=data.get('linealFactorGrade'),
            decrement_factor=data.get('decrementFactor'),
            threshold_factor=data.get('thresholdFactor'),
            up_losses=data.get('upLosses'),
            remb_on_connect=data.get('rembOnConnect')
        )

