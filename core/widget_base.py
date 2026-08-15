"""
Widget taban sınıfı.

Her widget türü (resim, saat, metin, vs.) mantıksal olarak bu
sınıfın etrafında döner. Şu an sadece "image" tipi çalışıyor -
diğer türleri _render_* fonksiyonları olarak buraya ekleyebilirsiniz.
"""

import os
import tkinter as tk


class Widget:
    """Ekranda görünen tek bir widget'ı temsil eder."""

    def __init__(self, manifest: dict, folder_path: str):
        self.manifest = manifest
        self.folder_path = folder_path
        self.window = None  # tkinter penceresi burada tutulacak

    def create_window(self, root: tk.Tk) -> tk.Toplevel:
        """
        Widget'ın ekranda göründüğü pencereyi oluşturur ve döndürür.

        NOT: Şu an basit bir "her zaman üstte, çerçevesiz pencere"
        yaklaşımı kullanılıyor (overrideredirect + topmost). Bu her
        iki işletim sisteminde de aynı kodla çalışır.
        "Gerçek" masaüstü widget'ı (duvar kağıdının üstünde ama
        ikonların altında) istenirse, bu kısmın Windows ve Linux
        için ayrı ayrı, platforma özel kodla değiştirilmesi gerekir.

        TODO (ekip): Farklı widget tipleri eklemek için buraya
        (manifest["type"] değerine göre) yeni dallanmalar ekleyin.
        """
        win = tk.Toplevel(root)
        win.overrideredirect(True)
        win.attributes("-topmost", True)

        x = self.manifest.get("x", 100)
        y = self.manifest.get("y", 100)
        w = self.manifest.get("width", 200)
        h = self.manifest.get("height", 200)
        win.geometry(f"{w}x{h}+{x}+{y}")

        widget_type = self.manifest.get("type")
        if widget_type == "image":
            self._render_image(win, w, h)
        else:
            # TODO: diğer widget tipleri (saat, metin, custom script...)
            tk.Label(win, text=f"[{widget_type}] türü henüz desteklenmiyor").pack()

        self.window = win
        return win

    def _render_image(self, win: tk.Toplevel, w: int, h: int):
        """Resmi klasörden okuyup pencereye basar."""
        from PIL import Image, ImageTk

        image_path = os.path.join(self.folder_path, self.manifest["path"])
        img = Image.open(image_path).resize((w, h))
        photo = ImageTk.PhotoImage(img)

        label = tk.Label(win, image=photo, bd=0)
        label.image = photo  # referansı kaybetmemek için (tkinter'ın bilinen tuzağı)
        label.pack()

        # TODO (ekip): sürükle-bırak ile taşıma buraya eklenebilir.
        # label.bind("<ButtonPress-1>", ...)
        # label.bind("<B1-Motion>", ...)
