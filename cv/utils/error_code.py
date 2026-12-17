import logging

from milo_log.error_types import ErrorCode, ErrorConfig


# Camera error codes
class CameraErrorCode(ErrorCode):
    NONE = "CAMERA_NONE"
    CONNECTION_FAILED = "CAMERA_CONNECTION_FAILED"
    CONNECTION_LOST = "CAMERA_CONNECTION_LOST"
    DEVICE_NOT_FOUND = "CAMERA_DEVICE_NOT_FOUND"
    PERMISSION_DENIED = "CAMERA_PERMISSION_DENIED"
    INVALID_SOURCE = "CAMERA_INVALID_SOURCE"
    UNSUPPORTED_BACKEND = "CAMERA_UNSUPPORTED_BACKEND"
    NOT_INITIALIZED = "CAMERA_NOT_INITIALIZED"
    FRAME_READ_FAILED = "CAMERA_FRAME_READ_FAILED"
    EMPTY_FRAME = "CAMERA_EMPTY_FRAME"
    FRAME_TIMEOUT = "CAMERA_FRAME_TIMEOUT"
    CONFIGURATION_FAILED = "CAMERA_CONFIGURATION_FAILED"
    DISPLAY_FAILED = "CAMERA_DISPLAY_FAILED"
    RELEASE_FAILED = "CAMERA_RELEASE_FAILED"
    END_OF_STREAM = "CAMERA_END_OF_STREAM"
    UNKNOWN_ERROR = "CAMERA_UNKNOWN_ERROR"


# Image detection error codes
class ImageDetectionErrorCode(ErrorCode):
    NONE = "DETECTION_NONE"
    MODEL_NOT_FOUND = "DETECTION_MODEL_NOT_FOUND"
    MODEL_LOAD_FAILED = "DETECTION_MODEL_LOAD_FAILED"
    MODEL_NOT_INITIALIZED = "DETECTION_MODEL_NOT_INITIALIZED"
    UNSUPPORTED_DEVICE = "DETECTION_UNSUPPORTED_DEVICE"
    DEVICE_UNAVAILABLE = "DETECTION_DEVICE_UNAVAILABLE"
    INVALID_INPUT = "DETECTION_INVALID_INPUT"
    INVALID_CONFIGURATION = "DETECTION_INVALID_CONFIGURATION"
    INFERENCE_FAILED = "DETECTION_INFERENCE_FAILED"
    INFERENCE_TIMEOUT = "DETECTION_INFERENCE_TIMEOUT"
    TRACKER_INIT_FAILED = "DETECTION_TRACKER_INIT_FAILED"
    TRACKING_FAILED = "DETECTION_TRACKING_FAILED"
    OUT_OF_MEMORY = "DETECTION_OUT_OF_MEMORY"
    DRAW_FAILED = "DETECTION_DRAW_FAILED"
    UNKNOWN_ERROR = "DETECTION_UNKNOWN_ERROR"


# Error configurations
ERROR_CONFIGS: dict[ErrorCode, ErrorConfig] = {

    # ==================== Camera ====================

    CameraErrorCode.NONE: ErrorConfig(
        level=logging.INFO,
        notify_user=False,
        message=""
    ),
    CameraErrorCode.CONNECTION_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Camera unavailable."
    ),
    CameraErrorCode.CONNECTION_LOST: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Camera connection lost."
    ),
    CameraErrorCode.DEVICE_NOT_FOUND: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Camera device not found."
    ),
    CameraErrorCode.PERMISSION_DENIED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Camera access denied."
    ),
    CameraErrorCode.INVALID_SOURCE: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Invalid camera source."
    ),
    CameraErrorCode.UNSUPPORTED_BACKEND: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Unsupported camera backend."
    ),
    CameraErrorCode.NOT_INITIALIZED: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Camera is not initialized."
    ),
    CameraErrorCode.FRAME_READ_FAILED: ErrorConfig(
        level=logging.WARNING,
        notify_user=False,
        message="Failed to read camera frame."
    ),
    CameraErrorCode.EMPTY_FRAME: ErrorConfig(
        level=logging.WARNING,
        notify_user=False,
        message="Empty camera frame received."
    ),
    CameraErrorCode.FRAME_TIMEOUT: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Camera is not responding."
    ),
    CameraErrorCode.CONFIGURATION_FAILED: ErrorConfig(
        level=logging.WARNING,
        notify_user=False,
        message="Failed to configure camera."
    ),
    CameraErrorCode.DISPLAY_FAILED: ErrorConfig(
        level=logging.WARNING,
        notify_user=False,
        message="Failed to display camera frame."
    ),
    CameraErrorCode.RELEASE_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Failed to release camera."
    ),
    CameraErrorCode.END_OF_STREAM: ErrorConfig(
        level=logging.INFO,
        notify_user=False,
        message="End of video stream."
    ),
    CameraErrorCode.UNKNOWN_ERROR: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="An unexpected camera error occurred."
    ),

    # ================= Image Detection =================

    ImageDetectionErrorCode.NONE: ErrorConfig(
        level=logging.INFO,
        notify_user=False,
        message=""
    ),
    ImageDetectionErrorCode.MODEL_NOT_FOUND: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Object detection model not found."
    ),
    ImageDetectionErrorCode.MODEL_LOAD_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Failed to load object detection model."
    ),
    ImageDetectionErrorCode.MODEL_NOT_INITIALIZED: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Object detection model is not initialized."
    ),
    ImageDetectionErrorCode.UNSUPPORTED_DEVICE: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Unsupported inference device."
    ),
    ImageDetectionErrorCode.DEVICE_UNAVAILABLE: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Inference device unavailable."
    ),
    ImageDetectionErrorCode.INVALID_INPUT: ErrorConfig(
        level=logging.WARNING,
        notify_user=False,
        message="Invalid image input."
    ),
    ImageDetectionErrorCode.INVALID_CONFIGURATION: ErrorConfig(
        level=logging.ERROR,
        notify_user=False,
        message="Invalid detection configuration."
    ),
    ImageDetectionErrorCode.INFERENCE_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Object detection failed."
    ),
    ImageDetectionErrorCode.INFERENCE_TIMEOUT: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Object detection is not responding."
    ),
    ImageDetectionErrorCode.TRACKER_INIT_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Failed to initialize object tracker."
    ),
    ImageDetectionErrorCode.TRACKING_FAILED: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="Object tracking failed."
    ),
    ImageDetectionErrorCode.OUT_OF_MEMORY: ErrorConfig(
        level=logging.CRITICAL,
        notify_user=True,
        message="Insufficient memory for object detection."
    ),
    ImageDetectionErrorCode.DRAW_FAILED: ErrorConfig(
        level=logging.WARNING,
        notify_user=False,
        message="Failed to draw detection results."
    ),
    ImageDetectionErrorCode.UNKNOWN_ERROR: ErrorConfig(
        level=logging.ERROR,
        notify_user=True,
        message="An unexpected object detection error occurred."
    ),
}