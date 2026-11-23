import cv2
from config import settings

class HUDRenderer:
    def __init__(self,frame_width:int,frame_height:int):
        self.w = frame_width
        self.h = frame_height

        self.reticle_x = float(frame_width//2)
        self.reticle_y = float(frame_height//2)

    def update_gimbal(self,pan_cmd:float,tilt_cmd:float,dt:float):
        self.reticle_x += pan_cmd*dt #10.0 görsel hız ölçeği
        self.reticle_y += tilt_cmd*dt

        self.reticle_x = max(0.0,min(float(self.w-1),self.reticle_x))
        self.reticle_y = max(0.0,min(float(self.h-1),self.reticle_y))


    def draw(self,frame,detections:list[dict],locked_target:dict|None,
             roi_box:list[int],fps:float,pan_cmd:float,tilt_cmd:float):

        rx1,ry1,rx2,ry2=roi_box

        cv2.rectangle(frame,(rx1,ry1),(rx2,ry2),settings.COLOR_WARNING,settings.LINE_THICKNESS)
        cv2.putText(frame,"ROI ZONE",(rx1,ry1-5),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,255),1)



        for target in detections:
            if locked_target and target is locked_target:
                continue
            x1,y1,x2,y2 = target["bbox"]
            label = f"ID: {target.get('track_id')} | S: {target.get('threat_score',0):.0f}"
            cv2.rectangle(frame,(x1,y1),(x2,y2),settings.COLOR_PRIMARY,1)
            cv2.putText(frame,label,(x1,y1-5),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,255,0),1)

        if locked_target is not None:
            x1,y1,x2,y2 = locked_target["bbox"]
            tcx,tcy = locked_target["center"]
            label = f"[LOCKED] ID: {locked_target.get('track_id')} | S: {locked_target.get('threat_score',0):.1f}"

            cv2.rectangle(frame,(x1,y1),(x2,y2),settings.COLOR_LOCKED,settings.LINE_THICKNESS)
            cv2.putText(frame,label,(x1,y1-5),cv2.FONT_HERSHEY_SIMPLEX,0.55,settings.COLOR_LOCKED,settings.LINE_THICKNESS)
            cv2.line(frame,(int(self.reticle_x),int(self.reticle_y)),(tcx,tcy),settings.COLOR_WARNING,1)

        self._draw_tactical_reticle(frame,is_locked=(locked_target is not None))

        status = "LOCKED" if locked_target else "SCANNING"
        cv2.putText(frame, f"FPS: {fps:.1f} | MODE: {status}", (15, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255),
                    2)
        cv2.putText(frame, f"PAN: {pan_cmd:.1f} | TILT: {tilt_cmd:.1f}", (15, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (255, 255, 255), 1)

        return frame

    def _draw_tactical_reticle(self, frame, is_locked: bool):
        if is_locked:
            color = (0,0,255)
        else:
            color = (0, 255, 180)

        gx, gy = int(self.reticle_x), int(self.reticle_y)

        cv2.circle(frame,(gx,gy),2,color,-1)

        gap = 8
        length = 28

        cv2.line(frame, (gx - length, gy), (gx - gap, gy), color, 1)
        cv2.line(frame, (gx + gap, gy), (gx + length, gy), color, 1)

        cv2.line(frame, (gx, gy - length), (gx, gy - gap), color, 1)
        cv2.line(frame, (gx, gy + gap), (gx, gy + length), color, 1)

        box_r =35
        tick = 10

        cv2.line(frame, (gx - box_r, gy - box_r), (gx - box_r + tick, gy - box_r), color, 2)
        cv2.line(frame, (gx - box_r, gy - box_r), (gx - box_r, gy - box_r + tick), color, 2)

        cv2.line(frame, (gx + box_r, gy - box_r), (gx + box_r - tick, gy - box_r), color, 2)
        cv2.line(frame, (gx + box_r, gy - box_r), (gx + box_r, gy - box_r + tick), color, 2)

        cv2.line(frame, (gx - box_r, gy + box_r), (gx - box_r + tick, gy + box_r), color, 2)
        cv2.line(frame, (gx - box_r, gy + box_r), (gx - box_r, gy + box_r - tick), color, 2)

        cv2.line(frame, (gx + box_r, gy + box_r), (gx + box_r - tick, gy + box_r), color, 2)
        cv2.line(frame, (gx + box_r, gy + box_r), (gx + box_r, gy + box_r - tick), color, 2)