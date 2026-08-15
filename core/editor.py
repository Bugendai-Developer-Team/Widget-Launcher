"""
Dahili düzenleyici - İSKELET.

Bu dosya bilerek yarım bırakıldı; projenin en "ekip kararı gerektiren"
parçası burası, o yüzden tamamlamayı size bırakıyoruz.

Hedef:
    Kullanıcı bir widget'a sağ tıkladığında (veya çift tıkladığında)
    küçük bir panel açılsın. Bu panelde konum / boyut / opaklık gibi
    değerler değiştirilebilsin. Değişiklik hem o anda ekrandaki
    pencereye hem de widget.json dosyasına anında yazılsın.

Öneri akış:
    1) Widget.window üzerine sağ tık bağla (bind) -> Editor(widget) aç
    2) Editor içinde birkaç tk.Scale (slider) veya tk.Entry ile
       x, y, width, height, opacity değerlerini göster
    3) Değer her değiştiğinde: widget.window.geometry(...) ile anında
       ekrana uygula + self.save_manifest() ile dosyaya yaz
"""

import json
import os


class Editor:
    def __init__(self, widget):
        self.widget = widget
        # TODO: küçük bir tk.Toplevel panel oluştur
        # TODO: panel içine slider/entry'ler yerleştir
        # TODO: her değişiklikte widget.window'u güncelle + save_manifest() çağır

    def save_manifest(self):
        """Widget'ın güncel değerlerini widget.json'a geri yazar."""
        manifest_path = os.path.join(self.widget.folder_path, "widget.json")
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(self.widget.manifest, f, indent=2, ensure_ascii=False)
