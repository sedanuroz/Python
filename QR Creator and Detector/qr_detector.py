import cv2
import json
import time

def qr_to_json_converter():
    # WeChat QR Dedektörünü başlat
    detector = cv2.wechat_qrcode_WeChatQRCode()

    # Kamera/Simülasyon akışını başlat
    cap = cv2.VideoCapture(0)

    print("QR Okuyucu aktif... JSON dönüşümü ve zaman ölçümü yapılıyor.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # İşlemin başladığı anı kaydet
        baslangic_zamani = time.time()

        # QR kodunu tespit et ve içeriği oku
        res, points = detector.detectAndDecode(frame)

        for content in res:
            if content:
                # Okuma tamamlandığı anı kaydet
                bitis_zamani = time.time()
                gecen_sure = bitis_zamani - baslangic_zamani

                try:
                    # İçeriği JSON objesine çevir
                    json_data = json.loads(content)
                    
                    print("--- QR Çözümlendi ---")
                    print(f"Okuma Süresi: {gecen_sure:.4f} saniye")
                    print(json.dumps(json_data, indent=4, ensure_ascii=False))
                    print("-" * 25)
                    
                except json.JSONDecodeError:
                    print(f"Okuma Süresi: {gecen_sure:.4f} saniye")
                    print(f"Uyarı: İçerik JSON değil: {content}")

        # Görüntü penceresi
        cv2.imshow("QR Detector", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    qr_to_json_converter()
