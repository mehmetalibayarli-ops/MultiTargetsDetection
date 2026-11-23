import time
import cv2
from config import settings
from core.video_stream import VideoStream
from core.detector import TargetDetector
from core.target_logic import PIDController,TargetPrioritizer
from ui.hud import HUDRenderer




detector = TargetDetector()
prioritizer = TargetPrioritizer(settings.FRAME_WIDTH,settings.FRAME_HEIGHT)
pid_pan = PIDController(settings.PID_KP,settings.PID_KI,settings.PID_KD)
pid_tilts = PIDController(settings.PID_KP,settings.PID_KI,settings.PID_KD)

hud = HUDRenderer(settings.FRAME_WIDTH,settings.FRAME_HEIGHT)
prev_time = time.perf_counter()

with VideoStream(settings.VIDEO_SOURCE) as stream:
    while True:
        ret,frame = stream.read_frame()
        if not ret:
            break

        curr_time = time.perf_counter()
        dt = min(curr_time - prev_time, 0.05)
        prev_time = curr_time
        fps = stream.get_fps()

        detections = detector.detect_and_track(frame)
        locked_target = prioritizer.select_target(detections)

        if locked_target:
            tcx,tcy= locked_target['center']

            error_x = tcx - hud.reticle_x
            error_y = tcy - hud.reticle_y

            pan_cmd = pid_pan.compute(error_x,dt)
            tilt_cmd = pid_tilts.compute(error_y,dt)

            hud.update_gimbal(pan_cmd,tilt_cmd,dt)
        else:
            pid_pan.reset()
            pid_tilts.reset()
            pan_cmd, tilt_cmd = 0.0, 0.0

        output_frame = hud.draw(frame,detections=detections,locked_target=locked_target,
                                roi_box=prioritizer.roi_box,fps=fps,pan_cmd=pan_cmd,tilt_cmd=tilt_cmd)

        cv2.imshow(settings.WINDOW_NAME,output_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cv2.destroyAllWindows()






