from pathlib import Path
import cv2
import platform

from milo_log.logger_manager import LoggerManager
from cv.camera import Camera
from cv.image_detection import ImageDetection
from cv.utils.error_code import CameraErrorCode, ERROR_CONFIGS

class ComputerVision:
    def __init__(self):
        self.logger_manager = LoggerManager(
            log_dir="logs",
            error_configs=ERROR_CONFIGS
        )

    def test(self):
        self.logger_manager.set_logger("Camera")
        self.logger_manager.set_logger("ImageDetection")
        camera_logger = self.logger_manager.get_logger("Camera")
        image_detection_logger = self.logger_manager.get_logger("ImageDetection")
        if camera_logger is None or image_detection_logger is None:
            raise RuntimeError("Logger not registed")

        output_dir = Path("cv/outputs")
        output_dir.mkdir(parents=True, exist_ok=True)
        writer: cv2.VideoWriter | None = None
        detector = None

        if Path("/etc/nv_tegra_release").exists():
            detector = ImageDetection(
                logger=image_detection_logger,
                model_path="models/yolo26n_fp16_nmsfree.engine",
                device=0,
                conf=0.25,
                imgsz=640
            )
        elif platform.system() == "Darwin":
            detector = ImageDetection(
                logger=image_detection_logger,
                model_path="models/yolo26n.pt",
                device="mps",
                conf=0.25,
                imgsz=640
            )

        if detector is None:
            raise RuntimeError("image detection is None.")

        try:
            with Camera(source="cv/videos/test.mp4", logger=camera_logger) as camera:
                fps = camera.get_fps()
                if fps <= 0:
                    fps = 30.0
                    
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

                    if writer is None:
                        height, width = annotated_frame.shape[:2]

                        writer = cv2.VideoWriter(
                            str(output_dir / "tracking.mp4"),
                            cv2.VideoWriter_fourcc(*"mp4v"),
                            fps,
                            (width, height)
                        )

                        if not writer.isOpened():
                            raise RuntimeError("Failed to open VideoWriter")

                    writer.write(annotated_frame)

        finally:
            if writer is not None:
                writer.release()

if __name__ == "__main__":
    cv = ComputerVision()
    cv.test()
        
        