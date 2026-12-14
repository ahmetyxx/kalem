# Kalem Kamera

Seeed Studio XIAO ESP32-S3 Sense icin kamera goruntuleyici.

1. Kart acilinca Kalem-Kamera Wi-Fi agina baglanin.
2. Sifre: kalem2026
3. http://192.168.4.1 adresini acin.
4. Fotograf indir dugmesi JPEG dosyasini bilgisayara kaydeder.

Bu ag internet saglamaz. Goruntuler SD karta otomatik kaydedilmez.
VS Code icinde Ctrl+Shift+P > Simple Browser: Show ile ayni adres acilabilir.

Derleme: pio run
Yukleme: pio run -t upload --upload-port COM3
Seri monitor: pio device monitor -p COM3 -b 115200

Pin eslemesi: https://wiki.seeedstudio.com/xiao_esp32s3_camera_usage/

OV3660 ve PSRAM varsa, Fotograf indir dugmesi ve fiziksel cekim dugmesi
2048 x 1536 fotograf ceker. QXGA kare zamaninda gelmezse kamera sirasiyla
1600 x 1200 ve onizleme cozunurlugunu dener.

Bilgisayarda JPEG'i islemek icin Python ve Pillow ile:

```powershell
python -m pip install Pillow
python tools/enhance_photo.py kalem-fotograf.jpg kalem-iyilestirilmis.png
```

Gri tonlamali PNG icin komuta `--grayscale` ekleyin.
