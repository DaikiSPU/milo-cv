from utils.logger_manager import LoggerManager
from camera import Camera
from image_detection import ImageDetection
from utils.error_types import CameraErrorCode
import cv2

class ComputerVision:
    def __init__(self):
        self.logger_manager = LoggerManager(log_dir="logs")

    def test(self):
        self.logger_manager.set_logger("Camera")
        self.logger_manager.set_logger("ImageDetection")
        camera_logger = self.logger_manager.get_logger("Camera")
        image_detection_logger = self.logger_manager.get_logger("ImageDetection")
        if camera_logger is None or image_detection_logger is None:
            raise RuntimeError("Logger not registed")

        detector = ImageDetection(
            logger=detection_logger,
            model_path="models/yolo26n_fp16_nmsfree.engine",
            device=0,
            conf=0.25,
            imgsz=640
        )

        try:
            with Camera(source="videos/test.mp4", logger=camera_logger) as camera:
                while True:
                    success, frame = camera.read()
                    if not success:
                        camera_logger.report(CameraErrorCode.NONE, "camera read not succeed or camera ended.")
                        break
                    if frame is None:
                        camera_logger.report(CameraErrorCode.NONE, "camera frame none.")
                        break
                    result = detector.track(frame)
                    annotated_frame = detector.draw(result)
                    if camera.display(annotated_frame) == ord("q"):
                        break
        finally:
            cv2.destroyAllWindows()

if __name__ == "__main__":
    cv = ComputerVision()
    cv.test()
        
        