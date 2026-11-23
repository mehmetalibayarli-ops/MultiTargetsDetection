#Video ve Ekran ayarları
VIDEO_SOURCE = "test_video.mp4"

FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

WINDOW_NAME = "UAV Tactical Vision System"

TARGET_FPS = 30.0 #Hedeflenen fps
FPS_AVG_WINDOW = 30


#Model ve Donanım Ayarları

MODEL_PATH = "yolov8s.pt"
DEVICE = "mps"
CONF_THRESHOLD = 0.25 # Güven eşiği
TARGET_CLASSES = [0, 2, 3, 5, 6, 7, 8]



#Taktik HUD ve Renk Paleti

COLOR_PRIMARY = (0,255,0) #Askeri yeşil
COLOR_LOCKED = (0,0,255) #Kırmızı
COLOR_WARNING = (0,165,255) #Yasaklı bölge sınırları için sarı/turuncu
FONT_SCALE = 0.6
LINE_THICKNESS = 2


PID_KP = 1.5
PID_KI = 0.05
PID_KD = 0.25