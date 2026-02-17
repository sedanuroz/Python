🚀 Drone Mission QR System<br>
Bu proje, İHA (İnsansız Hava Aracı) sürüleri için dinamik görev komutları içeren QR kodlar oluşturmak ve yönetmek amacıyla geliştirilmiştir. Sistem, özellikle Teknofest Sürü İHA standartlarına uygun kompleks görev setlerini destekler.

📋 Proje Özellikleri<br>
Dinamik Görev Tanımlama: Formasyon tipi, pitch/roll manevraları, irtifa değişimi ve bekleme sürelerini içeren detaylı veri yapısı.

🛠 Teknik Detaylar<br>
Sistem aşağıdaki temel bileşenleri QR içerisine gömer:<br>
Formasyon Tipleri: OKBASI, V_FORMASYONU, CIZGI_FORMASYONU.<br>
Hareket Komutları: Pitch ve Roll değerleri ile hassas manevra kontrolü.<br>
İrtifa Yönetimi: Görev bazlı + / - irtifa değişim komutları.<br>
Takım Yönlendirme: Farklı takımlar (team_1, team_2, team_3) için özel sonraki hedef ID'leri.<br>

🚀 Kurulum ve Kullanım
1. Gereksinimler
Sisteminizde Python 3.x yüklü olmalıdır. Gerekli kütüphaneyi şu komutla yükleyin:
Bash
pip install qrcode[pil]<br>
2. Çalıştırma
Ana dizinde terminali açın ve şu komutu çalıştırın:

Bash
python qr_creator.py
[!IMPORTANT]
Not: Kod çalıştıktan sonra teknofest_qrs/ klasörü altında 6 adet görev görseli otomatik olarak oluşturulacaktır.


![WhatsApp Image 2026-02-17 at 20 26 54](https://github.com/user-attachments/assets/d85f47f0-a7aa-4b16-9319-bdd17004193c)
![WhatsApp Image 2026-02-17 at 20 31 24](https://github.com/user-attachments/assets/58c6b210-fa0d-4587-a835-ec58fcf7e8da)

