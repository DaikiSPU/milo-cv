from utils.logger_manager import LoggerManager
from utils.error_reporter import ErrorReporter

class Main:
    def __init__(self):
        self.logger_manager = LoggerManager(log_dir="logs")
        self.repoter = ErrorReporter()

    def main(self):
        self.logger_manager.set_logger("Camera")
        camera_logger = self.logger_manager.get_logger("Camera")
        if camera_logger is None:
            raise RuntimeError("Logger not registed")
        