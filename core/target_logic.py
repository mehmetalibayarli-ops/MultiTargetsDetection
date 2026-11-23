import math


class PIDController:
    def __init__(self,kp: float, ki: float, kd: float, integral_limit: float = 500.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral_limit = integral_limit
        self.integral = 0.0
        self.prev_error = 0.0


    def reset(self):
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self,error:float,dt:float):
        if dt <= 0:
            return 0.0

        p_term = error*self.kp

        self.integral += error*dt
        self.integral = max(-self.integral_limit,min(self.integral,self.integral_limit))

        i_term = self.ki*self.integral

        derivative = (error - self.prev_error) / dt
        d_term = self.kd*derivative

        self.prev_error = error

        return p_term + i_term + d_term



class TargetPrioritizer:
    def __init__(self,frame_width:int,frame_height:int,hysteresis_bonus: float = 1.2):
        self.w = frame_width
        self.h = frame_height

        self.hysteresis_bonus = hysteresis_bonus

        self.frame_area = self.w*self.h
        self.center_x=self.w//2
        self.center_y=self.h//2

        self.roi_box = [int(self.w*0.4),int(self.h*0.4),int(self.w*0.6),int(self.h*0.6)]

        self.locked_target_id = None

    def _is_in_roi(self,cx,cy):
        x1,y1,x2,y2 = self.roi_box
        if x1 <= cx <= x2 and y1 <= cy <= y2:
            return True
        else:
            return False

    def _calculate_threat_score(self,target:dict)->float:
        x1,y1,x2,y2 = target['bbox']
        cx,cy = target['center']
        class_id = target['class_id']
        track_id = target.get('track_id')

        roi_score = 40.0 if self._is_in_roi(cx, cy) else 0.0

        box_area = (x2-x1)*(y2-y1)
        area_score = min(30.0,(box_area/self.frame_area)*300.0)

        distance = math.hypot(cx-self.center_x,cy-self.center_y)
        max_distance = math.hypot(self.center_x,self.center_y)
        center_score = max(0.0,20*(1.0-(distance/max_distance)))

        class_weights = {7: 10.0, 5: 8.0, 2: 6.0, 3: 5.0, 0: 3.0}
        class_score = class_weights.get(class_id, 2.0)

        score = roi_score + area_score + center_score + class_score

        if track_id is not None and track_id == self.locked_target_id:
            score *=self.hysteresis_bonus

        return score



    def select_target(self,detections:list[dict])->dict|None:
        if not detections:
            self.locked_target_id = None
            return None

        for target in detections:
            target["threat_score"] = self._calculate_threat_score(target)

        best_target = max(detections, key=lambda x: x["threat_score"])
        self.locked_target_id = best_target.get("track_id")
        return  best_target


