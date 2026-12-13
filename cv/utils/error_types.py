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

@dataclass(frozen=True)
class ErrorConfig:
    level: int
    notify_user: bool
    message: str

"""
Configs for the errors
"""
ERROR_CONFIGS: dict[ErrorCode, ErrorConfig] = {
    CameraErrorCode.CONNECTION_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        user_message="Camera unavailable."
    )
}