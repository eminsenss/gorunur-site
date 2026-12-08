---
name: gorunur-seo-geo
description: gorunur360.com sitesinde sayfa ekleme, başlık/metin değiştirme, sitemap, robots.txt, llms.txt, JSON-LD şema veya yapay zekâ görünürlüğü (GEO) işi yapılırken kullan.
---

# Görünür — Teknik SEO ve GEO kuralları

Site: statik HTML, Vercel'de, `https://www.gorunur360.com` (www'lu adres asıl adres). Panel (`panel.gorunur360.com`) yalnızca yöneticiye açık, `noindex`; ona dokunma.

## Adresler
- `vercel.json` içinde `cleanUrls: true` var. Sayfa adresleri uzantısız yazılır: `/karne`, `/fiyatlar`. `.html`'li adresler otomatik yönlenir.
- canonical, `og:url`, `hreflang`, sitemap ve llms.txt'deki adresler **her zaman** `https://www.gorunur360.com/<slug>` biçiminde, uzantısız.
- Yeni sayfa eklenince: `sitemap.xml`'e `<loc>` + `<lastmod>` ekle, `llms.txt`'ye bir satır ekle, `python3 tools/schema.py` çalıştır.
- Yayından sonra sitemap'teki her adresin 200 döndüğünü kontrol et.

## Cevap odaklı bloklar (answer-first)
- Her hizmet `H2`/`H3` başlığının hemen altında 40-60 kelimelik, dolgusuz bir özet paragraf olsun: ne yapıyoruz, kime, nasıl, sınırı ne.
- Ana sayfada ilk 150 kelime markayı netleştirir: Görünür, İstanbul'dan yerel esnafa hizmet veren bağımsız bir Google İşletme Profili hizmeti; yapay zekâyla yorum cevabı taslağı, WhatsApp onayı, haftalık harita sırası ölçümü.

## Yapılandırılmış veri
- `index.html` içinde elle yazılmış `Organization` + `WebSite` + `Service` grafiği var.
- `FAQPage` ve `BreadcrumbList` şemaları `tools/schema.py` ile sayfadaki gerçek SSS metninden üretilir (`<!-- schema:auto -->` bloğu). Bu bloğu elle düzenleme; SSS'yi değiştirip scripti yeniden çalıştır.
- Şemadaki her bilgi sayfada görünür olmalı. Sayfada olmayan puan, yorum sayısı, `aggregateRating` ekleme.

## Bot erişimi
- `robots.txt` tüm siteyi açık tutar; OAI-SearchBot, ChatGPT-User, GPTBot, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended adıyla `Allow: /`.
- `llms.txt` hizmetleri, paketleri, fiyatları, iletişim ve ilkeleri içerir. Fiyat ya da hizmet değişince llms.txt'yi de güncelle.

## Dürüstlük (zorunlu)
- Kaynağı olmayan istatistik, uydurma yorum, sahte referans yazma. Köşeli parantezli yer tutucu (`[N]`, `[3,60 TL]`) yayına çıkmasın.
- Google ile bağlantı ima etme. Üst sıra garantisi verme ("sıralamaya Google karar verir").
- Yorum karşılığında indirim/hediye önermeyi hiçbir metinde önerme (Google politikası).
