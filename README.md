# Otonom Elektro-Optik Hedef Takip ve Gimbal Sistemi

YOLOv8, ByteTrack ve çift eksenli PID kontrol mimarisiyle geliştirilmiş, gerçek zamanlı otonom hedef tespit, tehdit önceliklendirme ve sanal gimbal takip yazılımı. Apple Silicon (MPS) donanım hızlandırması üzerinde çalışacak şekilde tasarlanmıştır.

## Özellikler
- **Tespit ve Takip (`core/detector.py`):** YOLOv8 + ByteTrack ile gerçek zamanlı nesne tespiti ve kalıcı ID takibi.
- **Tehdit Önceliklendirme (`core/target_logic.py`):** ROI ihlali, hedef boyutu, merkeze yakınlık ve sınıf ağırlığına göre 0–100 arası tehdit puanı hesaplayan ve kilit sadakati (*hysteresis*) uygulayan karar motoru.
- **Çift Eksenli PID Kontrol (`core/target_logic.py`):** Pan (X) ve Tilt (Y) eksenleri için anti-windup korumalı bağımsız PID kontrolcüleri.
- **Taktik HUD (`ui/hud.py`):** Dinamik nişangah, hedef kilit kutuları ve anlık FPS/komut telemetrisi sunan operatör ekranı.

## Proje Yapısı
```text
├── config/settings.py      # Model, PID ve ekran ayarları
├── core/video_stream.py    # Video okuma ve FPS hesaplama
├── core/detector.py        # YOLOv8 + ByteTrack çıkarım modülü
├── core/target_logic.py    # PIDController ve TargetPrioritizer sınıfları
├── ui/hud.py               # Taktik HUD ve sanal gimbal çizimi
└── main.py                 # Ana çalışma döngüsü