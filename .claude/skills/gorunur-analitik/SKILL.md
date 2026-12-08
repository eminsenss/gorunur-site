---
name: gorunur-analitik
description: gorunur360.com'da GA4, Search Console, form kaydı (Supabase site_leads) veya e-posta bildirimiyle ilgili kurulum, değişiklik ya da test yapılırken kullan.
---

# Görünür — Analitik, form ve bildirim altyapısı

## GA4
- Ölçüm kimliği `G-MPX9DTKE7T`, yalnızca `main.js` içinde (`GA_ID`). HTML'e ikinci bir gtag/GTM etiketi ekleme; etiket tek kez yüklenmeli.
- gtag yalnızca çerez izni verilince yüklenir (KVKK). İzin yoksa event gönderilmez; bu beklenen davranış.
- Event'ler (`main.js`):
  - `whatsapp_click` — her `wa.me` linki; parametreler `cta` (data-wa), `location`, `page`
  - `trial_start` — "14 gün ücretsiz deneyin" butonları (`data-wa="cevap"|"takip"`); `plan`
  - `phone_click` — `tel:` linkleri; `cta` (data-tel)
  - `contact_form_submit` — karne formu Supabase'e başarıyla yazıldığında; `form_name`
- Yeni CTA eklerken `data-wa` / `data-tel` anahtarı ver; event'ler otomatik bağlanır.
- Test: çerezlere izin ver → tıkla → GA4 Realtime / DebugView'de event'i gör.
- Panel (`panel.gorunur360.com`) yalnızca yöneticiye özel; panel takibi ve alt alan adları arası oturum takibi kurulmayacak.

## Form → Supabase
- Proje `gorunur-panel` (ref `fjmnotquwqpowlexpvag`), tablo `public.site_leads` (`source`: karne | iletisim | deneme).
- Site yalnızca `sb_publishable_…` anahtarıyla **ekleme** yapabilir (RLS: anon insert, select yok). Bu anahtarı değiştirme, servis anahtarını asla siteye koyma.
- Yeni form eklenirse aynı tabloya farklı `source` ile yaz; tablo kısıtlarına (telefon `^(90)?0?5\d{9}$`, uzunluk sınırları) uy.

## Bildirim
- `site_leads` tablosuna kayıt düşünce `site_leads_notify` tetikleyicisi (pg_net) Google Apps Script web uygulamasına POST atar; script işletme sahibinin kişisel Gmail adresine e-posta gönderir (adres scriptin içinde, depoda değil).
- Apps Script yavaş açıldığında pg_net zaman aşımı kaydı düşebilir; e-posta yine gider.
- Soğuk e-posta için ısınan `gorunur360.org` / `.online` kutularını bildirim için kullanma.

## Test kaydı
Test için yalnızca `TEST` ile başlayan işletme adı ve `0555000000x` numarası kullan; test bitince yalnızca bu kayıtları sil.
