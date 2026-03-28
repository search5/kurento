# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCCertificateStats(RTCStats):

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, fingerprint: str, fingerprint_algorithm: str, base64_certificate: str, issuer_certificate_id: str) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.fingerprint: str = fingerprint
        self.fingerprint_algorithm: str = fingerprint_algorithm
        self.base64_certificate: str = base64_certificate
        self.issuer_certificate_id: str = issuer_certificate_id

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['fingerprint'] = self.fingerprint
        result['fingerprintAlgorithm'] = self.fingerprint_algorithm
        result['base64Certificate'] = self.base64_certificate
        result['issuerCertificateId'] = self.issuer_certificate_id
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCCertificateStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            fingerprint=data.get('fingerprint'),
            fingerprint_algorithm=data.get('fingerprintAlgorithm'),
            base64_certificate=data.get('base64Certificate'),
            issuer_certificate_id=data.get('issuerCertificateId')
        )

