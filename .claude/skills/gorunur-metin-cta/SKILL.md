---
name: gorunur-metin-cta
description: gorunur360.com için Türkçe site metni, başlık, buton (CTA) ya da buton altı mikro metni yazarken veya düzenlerken kullan.
---

# Görünür — Doğal Türkçe metin ve CTA kuralları

## Ses
- Yeni ve küçük bir marka: abartı yok, somut süreç var. Etken ve birinci çoğul: "hazırlıyoruz, ölçüyoruz, gönderiyoruz".
- Esnafa konuşur gibi sade, kısa cümleler. Teknik terim gerekiyorsa bir kez açıkla.
- Okur: kuaför, kafe, restoran, oto servis sahibi; bilgisayarla arası iyi olmayabilir.

## Yasaklı ifadeler
"Günümüzün hızla değişen dijital dünyasında", "çözüm ortağınız", "sınırları zorlayın", "devrim niteliğinde", "kusursuz deneyim", "hemen keşfedin", "detaylı bilgi için tıklayın", "bizimle iletişime geçmekten çekinmeyin". Ayrıca: "X değil, Y" kalıbıyla açılış, üçlü "ne X, ne Y, ne Z" listeleri, boş süsleyici sıfatlar.

## CTA mimarisi
- Ana dönüşüm: **14 gün ücretsiz deneme** (WhatsApp). İkincil: **ücretsiz profil karnesi** (form). Her ikisi de görünür kalır.
- Her ana butonun altında tek cümlelik tereddüt kıran mikro metin olsun, ör.:
  - "Karneniz 24 saat içinde WhatsApp'tan gelir. Ücret ve şifre istemiyoruz."
  - "Kart bilgisi istemiyoruz. Deneme bitmeden size yazıp devam edip etmeyeceğinizi soruyoruz."
  - "Formla uğraşmak istemiyorsanız işletmenizin adını WhatsApp'tan yazmanız yeterli."
- İletişim kanalları: WhatsApp (`data-wa="<anahtar>"`, link `main.js` üretir), telefon `tel:+905550518080` (`data-tel="<yer>"`), karne formu.
- Yalnızca tutulabilecek söz ver (ör. 24 saat içinde dönüş). Süre/fiyat değişirse llms.txt ve SSS'yi de güncelle.

## Onay akışı
Metin değişikliğini önce **Eski / Yeni** tablosuyla kullanıcıya sun, onay gelmeden yayına alma.

## Logo ve marka renkleri
- Logo: lacivert "G" harita iğnesi + turuncu halka. Dosyalar `assets/logo/` (renkli, beyaz, kare SVG ve 512 px PNG), `favicon.svg`, `favicon-96.png`, `apple-touch-icon.png`, paylaşım görseli `og-image.png` (1200×630).
- Logo renkleri: lacivert `#16307d`, turuncu `#f15a23`. Logoyu yeniden çizme veya renklerini değiştirme; bu dosyaları kullan.
