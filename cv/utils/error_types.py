from enum import Enum
from dataclasses import dataclass

import logging

class ErrorCode(str, Enum):
    pass

"""
ErrorCode for camera
"""
class CameraErrorCode(ErrorCode):
    NONE="NONE"
    CONNECTION_FAILED = "CONNECTION_FAILED"

class ImageDectionErrorCode(ErrorCode):
    NONE="NONE"

@dataclass(frozen=True)
class ErrorConfig:
    level: int
    notify_user: bool
    message: str

"""
Configs for the errors
"""
ERROR_CONFIGS: dict[ErrorCode, ErrorConfig] = {
    CameraErrorCode.NONE: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="UNKOWN ERROR"
    ),
    CameraErrorCode.CONNECTION_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Camera unavailable."
    )
}