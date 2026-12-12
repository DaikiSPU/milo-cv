import cv2
import platform
import logging

class Camera:
    def __init__(self, logger: logging.Logger):
        if platform.system() == "Windows":
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        else:
            print("Error platform")

    
