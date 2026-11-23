import time
import cv2
from config import settings
from collections import deque

class VideoStream:
    def __init__(self,source=settings.VIDEO_SOURCE,width=settings.FRAME_WIDTH,
                 height=settings.FRAME_HEIGHT):
        self.source = source
        self.width = width
        self.height = height

        self.cap = cv2.VideoCapture(self.source)
        if not self.cap.isOpened():
            raise ValueError(f"Görüntü kaynağı açılamadı : {self.source}")

        self.frame_times = deque(maxlen=settings.FPS_AVG_WINDOW)
        #Kayan Hafıza : En fazla 30(FPS_AVG_WINDOWS) tutan özel bir liste.

        self.prev_time = time.perf_counter()
        #Kronometre

    def read_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return False,None

        current_time = time.perf_counter()
        dt = current_time - self.prev_time

        self.frame_times.append(dt) #Kuyruğa ekledik
        self.prev_time = current_time #Son zaman damgasını güncelledik

        h,w = frame.shape[:2] #Okunan görüntünün mevcut boyutlarını aldık

        if w != self.width or h != self.height:
            frame = cv2.resize(frame,(self.width,self.height))

        return True,frame

    def get_fps(self):
        if not self.frame_times:
            return 0.0

        avg_dt = sum(self.frame_times) / len(self.frame_times)

        return 1.0/avg_dt if avg_dt > 0 else 0.0

    def release(self):
        if self.cap.isOpened():
            self.cap.release()

    def __enter__(self):
        return self

    def __exit__(self,exc_type,exc_value,exc_tb):
        self.release()






