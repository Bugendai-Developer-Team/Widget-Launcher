# Widget Launcher (iskelet)

Bu, konuştuğumuz gereksinimlere göre hazırlanmış başlangıç iskeleti.
Çalışan kısım: `widgets/` klasörünü tarayıp içindeki resimleri ekranda
gösteren minimal bir çekirdek. Geri kalanı ekibin üzerine inşa etmesi
için bilerek boş/eksik bırakıldı.

## Kurulum

```
pip install -r requirements.txt
```

## Çalıştırma

1. `widgets/ornek_widget/` klasörüne `resim.png` adında bir resim koyun
2. `python main.py` çalıştırın
3. Resim ekranda bir widget olarak belirmeli

## Klasör yapısı

```
widget-launcher/
├── main.py              # başlatıcı
├── core/
│   ├── loader.py        # widgets/ klasörünü tarar
│   ├── widget_base.py   # tek bir widget'ın ekrana çizilmesi
│   └── editor.py        # dahili düzenleyici (İSKELET - boş)
├── widgets/
│   └── ornek_widget/
│       └── widget.json  # örnek manifest
├── config/settings.json
└── requirements.txt
```

## Şimdilik yapılmış bir varsayım

Widget pencereleri şu an "her zaman üstte, çerçevesiz normal pencere"
mantığıyla çalışıyor (`overrideredirect` + `topmost`). Bu, Windows ve
Linux'ta aynı kodla çalışan en basit yaklaşım.

Eğer gerçekten "duvar kağıdının üstünde ama masaüstü ikonlarının
altında" davranış istiyorsanız (klasik desktop widget hissi), bu kısmın
platforma özel kodla (Windows API / Linux pencere yöneticisi) ayrıca
yazılması gerekiyor. Bunu bilerek şimdilik basit tuttuk.

## Ekibin tamamlaması gerekenler (TODO)

- **core/editor.py** — en büyük eksik. Sağ tık / çift tık ile açılan,
  konum-boyut-opaklık ayarlayan panel burada yazılmalı.
- **core/loader.py** — `widget.json` olmadan, sadece klasöre resim
  atılarak da widget oluşturulabilmesi (madde 6'daki hedef).
- **core/widget_base.py** — "image" dışında yeni widget tipleri
  (saat, metin, custom script) eklenmesi. Ayrıca sürükle-bırak ile
  taşıma.
- **main.py** — sistem tepsisi ikonu (örn. `pystray` ile), oradan
  kapatma / yeniden tarama.
- Windows ve Linux'ta gerçek testler — `overrideredirect` davranışı
  bazı pencere yöneticilerinde farklılık gösterebilir.
