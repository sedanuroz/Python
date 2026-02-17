🚀 Drone Mission QR System (Teknofest Ready)<br>
Bu proje, İHA (Drone) sürüleri için dinamik görev komutları içeren QR kodlar oluşturmak ve bu kodları yönetmek için tasarlanmıştır. Özellikle Teknofest Sürü İHA Yarışması standartlarına uygun olarak 6 farklı kompleks görev setini destekler.

📋 Proje Özellikleri
Dinamik Görev Tanımlama: Formasyon tipi, pitch/roll manevraları, irtifa değişimi ve bekleme sürelerini içeren detaylı JSON verisi.

Sürüden Ayrılma Desteği: Belirli drone ID'lerine göre sürüden ayrılma ve renk hedefli görev tanımlama.

Yüksek Hata Düzeltme: ERROR_CORRECT_H (High) seviyesi ile QR kodun bir kısmı hasar görse veya kötü ışıkta bile İHA kamerası tarafından okunabilme garantisi.

Otomatik Çıktı Yönetimi: Oluşturulan tüm QR kodları otomatik olarak teknofest_qrs klasöründe saklar.

🛠 Teknik Detaylar
Proje aşağıdaki temel bileşenlerden oluşur:

QR Creator: Görev listesini alır, JSON formatına küçültür ve .png formatında görselleştirir.

Görev Yapısı:

formasyon: OKBASI, V_FORMASYONU, CIZGI_FORMASYONU.

manevra: Pitch ve Roll dereceleri.

sonraki_qr: Takımlara özel bir sonraki hedef yönlendirmesi.
