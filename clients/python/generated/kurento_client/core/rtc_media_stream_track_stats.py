# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCMediaStreamTrackStats(RTCStats):
    """Statistics related to the media stream."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, track_identifier: str, remote_source: bool, ssrc_ids: list[str], frame_width: int, frame_height: int, frames_per_second: float, frames_sent: int, frames_received: int, frames_decoded: int, frames_dropped: int, frames_corrupted: int, audio_level: float, echo_return_loss: float, echo_return_loss_enhancement: float) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.track_identifier: str = track_identifier
        self.remote_source: bool = remote_source
        self.ssrc_ids: list[str] = ssrc_ids
        self.frame_width: int = frame_width
        self.frame_height: int = frame_height
        self.frames_per_second: float = frames_per_second
        self.frames_sent: int = frames_sent
        self.frames_received: int = frames_received
        self.frames_decoded: int = frames_decoded
        self.frames_dropped: int = frames_dropped
        self.frames_corrupted: int = frames_corrupted
        self.audio_level: float = audio_level
        self.echo_return_loss: float = echo_return_loss
        self.echo_return_loss_enhancement: float = echo_return_loss_enhancement

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['trackIdentifier'] = self.track_identifier
        result['remoteSource'] = self.remote_source
        result['ssrcIds'] = self.ssrc_ids
        result['frameWidth'] = self.frame_width
        result['frameHeight'] = self.frame_height
        result['framesPerSecond'] = self.frames_per_second
        result['framesSent'] = self.frames_sent
        result['framesReceived'] = self.frames_received
        result['framesDecoded'] = self.frames_decoded
        result['framesDropped'] = self.frames_dropped
        result['framesCorrupted'] = self.frames_corrupted
        result['audioLevel'] = self.audio_level
        result['echoReturnLoss'] = self.echo_return_loss
        result['echoReturnLossEnhancement'] = self.echo_return_loss_enhancement
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCMediaStreamTrackStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            track_identifier=data.get('trackIdentifier'),
            remote_source=data.get('remoteSource'),
            ssrc_ids=data.get('ssrcIds'),
            frame_width=data.get('frameWidth'),
            frame_height=data.get('frameHeight'),
            frames_per_second=data.get('framesPerSecond'),
            frames_sent=data.get('framesSent'),
            frames_received=data.get('framesReceived'),
            frames_decoded=data.get('framesDecoded'),
            frames_dropped=data.get('framesDropped'),
            frames_corrupted=data.get('framesCorrupted'),
            audio_level=data.get('audioLevel'),
            echo_return_loss=data.get('echoReturnLoss'),
            echo_return_loss_enhancement=data.get('echoReturnLossEnhancement')
        )

