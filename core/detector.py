from ultralytics import YOLO
from config import settings

class TargetDetector:
    def __init__(self):
        self.model = YOLO(settings.MODEL_PATH)
        #Model yolu

        self.device = settings.DEVICE
        self.conf = settings.CONF_THRESHOLD
        self.classes = settings.TARGET_CLASSES
        #Donanım ve filtre ayarları

        self.class_names = self.model.names
        #Modelin içindeki sınıf isimleri

    def detect_and_track(self,frame):
        results = self.model.track(
            source=frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=self.conf,
            classes=self.classes,
            device=self.device,
            verbose=False,
            imgsz=800,
        )

        if results[0].boxes.id is None:
            return []

        boxes = results[0].boxes.xyxy.cpu().numpy()
        track_ids=results[0].boxes.id.cpu().numpy()
        confs = results[0].boxes.conf.cpu().numpy()
        cls_ids = results[0].boxes.cls.cpu().numpy()

        detections = []
        for box,track_id,conf,cls_id \
                in zip(boxes,track_ids,confs,cls_ids):
            x1,y1,x2,y2 = box
            detection = {
                "track_id":int(track_id),
                "class_id":int(cls_id),
                "class_name":self.class_names[int(cls_id)],
                "conf":float(conf),
                "bbox":(int(x1),int(y1),int(x2),int(y2)),
                "center":(int((x1+x2)/2),int((y1+y2)/2))
            }
            detections.append(detection)

        return detections
