🚀 Drone Mission QR System (Teknofest Ready)<br>
Bu proje, İHA (Drone) sürüleri için dinamik görev komutları içeren QR kodlar oluşturmak ve bu kodları yönetmek için tasarlanmıştır. Özellikle Teknofest Sürü İHA Yarışması standartlarına uygun olarak 6 farklı kompleks görev setini destekler.
<br>
📋 Proje Özellikleri<br>
Dinamik Görev Tanımlama: Formasyon tipi, pitch/roll manevraları, irtifa değişimi ve bekleme sürelerini içeren detaylı JSON verisi.<br>

Sürüden Ayrılma Desteği: Belirli drone ID'lerine göre sürüden ayrılma ve renk hedefli görev tanımlama.<br>

Yüksek Hata Düzeltme: ERROR_CORRECT_H (High) seviyesi ile QR kodun bir kısmı hasar görse veya kötü ışıkta bile İHA kamerası tarafından okunabilme garantisi.<br>

Otomatik Çıktı Yönetimi: Oluşturulan tüm QR kodları otomatik olarak teknofest_qrs klasöründe saklar.<br>
<br><br><br>
🛠 Teknik Detaylar<br>
Proje aşağıdaki temel bileşenlerden oluşur:<br>

QR Creator: Görev listesini alır, JSON formatına küçültür ve .png formatında görselleştirir.<br>
<br><br>
Görev Yapısı:<br>

formasyon: OKBASI, V_FORMASYONU, CIZGI_FORMASYONU.<br>

manevra: Pitch ve Roll dereceleri.<br>

sonraki_qr: Takımlara özel bir sonraki hedef yönlendirmesi.<br>
