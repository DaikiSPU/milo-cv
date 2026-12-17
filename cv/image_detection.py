import numpy as np
from ultralytics import YOLO
from ultralytics.engine.results import Results

from milo_log.logger_manager import Logger
from cv.utils.error_code import ImageDetectionErrorCode

class ImageDetection:
    def __init__(
        self, 
        logger: Logger, 
        model_path: str, 
        device: str | int,
        conf: float = 0.1, 
        iou: float = 0.7,
        max_det:int = 300,
        imgsz: int = 640
    ) -> None:
        self._logger = logger
        self._device = device
        self._conf = conf
        self._iou = iou
        self._max_det = max_det
        self._imgsz = imgsz

        try:
            self._model = YOLO(model_path)
        except:
            self._logger.report(ImageDetectionErrorCode.NONE, "Failed to load YOLO model.")
            raise RuntimeError("Failed to load YOLO model.")

        self._logger.report(ImageDetectionErrorCode.NONE, f"YOLO model loaded: {model_path}")

    def detect(self, frame: np.ndarray) -> Results:
        results = self._model.predict(
            source=frame, 
            device=self._device, 
            conf=self._conf, 
            imgsz=self._imgsz,
            verbose=False
        )

        return results[0]

    def track(self, frame: np.ndarray, tracker_path: str="cv/configs/botsort_milo.yaml") -> Results:
        results = self._model.track(
            source=frame,
            device=self._device,
            conf=self._conf,
            imgsz=self._imgsz,
            iou=self._iou,
            max_det=self._max_det,
            rect=False,
            tracker=tracker_path,
            persist=True,
            verbose=False
        )

        return results[0]
                       
    def draw(self, result: Results) -> np.ndarray:
        return result.plot()

