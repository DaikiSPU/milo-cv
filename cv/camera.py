import cv2
import platform
from milo_log.logger_manager import Logger
from cv.utils.error_code import CameraErrorCode
import numpy as np

class Camera:
    def __init__(self, source: int | str, logger: Logger):
        self._source = source
        self._logger = logger
        self._cap: cv2.VideoCapture | None = None

        self._open()

    def display(self, frame: np.ndarray, window_name: str = "MILO Vision"):
        cv2.imshow(window_name, frame)
        return cv2.waitKey(1) & 0xFF

    def get_fps(self) -> float:
        if self._cap is None:
            return 0.0

        return self._cap.get(cv2.CAP_PROP_FPS)
 
    def _open(self) -> None:
        backend = self._get_backend()
        if backend is None:
            self._logger.report(CameraErrorCode.CONNECTION_FAILED, "backend is none")
            raise RuntimeError("backend is not specified.")
        self._cap = cv2.VideoCapture(
            self._source,
            backend
        )

        if not self._cap.isOpened():
            self._logger.report(CameraErrorCode.CONNECTION_FAILED ,"failed to open")
            self.close()
            raise RuntimeError("Failed to open a video source")

        self._logger.report(CameraErrorCode.CONNECTION_FAILED, f"Source opened: {self._source}")

    def read(self) -> tuple[bool, np.ndarray | None]:
        if self._cap is None:
            self._logger.report(CameraErrorCode.NONE, "cap is None")
            return False, None
        return self._cap.read()


    def _get_backend(self) -> int | None:
        backends = {
            "Windows": cv2.CAP_DSHOW,
            "Darwin": cv2.CAP_AVFOUNDATION,
            "Linux": cv2.CAP_ANY
        }
        return backends.get(
            platform.system(),
            None
        )

    def close(self) -> None:
        if self._cap is not None:
            self._cap.release()
            self._cap = None
            self._logger.report(CameraErrorCode.NONE, "Video source released.")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()


    
