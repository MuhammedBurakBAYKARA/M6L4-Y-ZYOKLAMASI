import cv2
from datetime import datetime

# Yüz algılama modeli
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Kamera (Windows için güvenli başlatma)
kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Kamera açıldı mı kontrol et
if not kamera.isOpened():
    print("Kamera açılamadı!")
    exit()

yoklama_alindi = False

while True:
    ret, frame = kamera.read()

    # Kameradan görüntü gelmezse döngüyü geç
    if not ret:
        continue

    gri = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Yüzleri algıla
    faces = face_cascade.detectMultiScale(gri, 1.3, 5)

    if len(faces) > 0 and not yoklama_alindi:
        isim = "Burak"
        saat = datetime.now().strftime("%H:%M:%S")
        print(f"{isim} yoklamaya katıldı - Saat: {saat}")
        yoklama_alindi = True

    cv2.imshow("Yuz Algilama ile Yoklama", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()