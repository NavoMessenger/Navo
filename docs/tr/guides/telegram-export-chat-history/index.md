---
layout: "product"
nav_exclude: true
lang: "tr"
permalink: "/tr/guides/telegram-export-chat-history/"
view: "export"
kind: "guide"
title: "Telegram sohbeti iki tarih arasında nasıl dışa aktarılır?"
short: "Sohbeti dışa aktarma"
search_terms: "Telegram sohbet dışa aktarma Telegram mesajları belirli tarihler arasında nasıl dışa aktarılır"
description: "Navo 4.3.4 geliştirme sürümünde Telegram sohbetini tarih aralığına göre TXT veya ZIP olarak dışa aktarabilirsiniz. Android 4.3.3 APK’sında Export chat history yoktur."
heading: "Tarihleri, medya türlerini ve dosya başına sınırı seçin"
steps:
  - "Sohbetin tamamına dönüp üst menüden dışa aktarmayı açın. Yerel saate göre başlangıç ve bitiş günleri dahildir."
  - "Sadece metin için medyayı kapatın. Fotoğraf istiyorsanız listeyi genişletin, yalnızca fotoğrafları işaretleyin ve her dosya için üst sınırı ayarlayın."
  - "İşlemi başlatın, hesap veya sohbet değiştirmeden kayıt konumunu seçin. ZIP içindeki history.txt dosyasını kontrol edin. Saatler UTC olarak yazıldığından yerel tarih farklı olabilir."
example: "1 ile 3 Haziran arasındaki fotoğraflar için 10 MB sınırı koyarsanız kaydedilebilen 8 MB boyutundaki bir fotoğraf arşive girer, 12 MB olan atlanır."
question: "Dışa aktarma seçeneği veya bazı mesajlar neden eksik?"
tip: "Gizli ve içerik korumalı sohbetler dışa aktarılamaz. Kendini imha eden, korunan veya kaydedilmesine izin verilmeyen mesajlar atlanır. Eksik eklerin türünü ve boyutunu kontrol edin."
published_on: "2026-12-21"
last_modified_at: "2026-12-21"
check: "UTC+8 bölgesinde 1 Haziran 00.30’da gönderilen mesaj 1 Haziran seçimine girer. history.txt dosyasında 31 Mayıs 16.30’u arayın. Z harfi UTC’yi gösterir."
---
